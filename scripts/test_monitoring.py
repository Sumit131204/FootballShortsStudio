"""Offline fixtures only. Never access the live ledger or OAuth vault."""
import json
from datetime import timedelta
from unittest import TestCase
from unittest.mock import patch
import channel as ch
import monitoring as m
import test_phase_c as fixtures
import learning


class Monitor(TestCase):
    setUp=fixtures.PhaseC.setUp
    episode=fixtures.PhaseC.episode

    def test_schedule(self):
        self.episode(0)
        api=fixtures.Synthetic()
        at=lambda h: fixtures.T+timedelta(hours=h)
        for h in range(73):
            if h:
                self.assertEqual(m.ready(self.c,at(h)),h%3==0)
            if h%3: continue
            ch.collect(self.c,api,at(h))
            ch.setting(self.c,"monitor_started",at(h).isoformat())
            self.assertFalse(m.ready(self.c,at(h)))
        self.assertEqual(sum(k=="reports" for k,p in api.calls),13*6)
        self.assertFalse(m.ready(self.c,at(75)))
        self.assertTrue(m.ready(self.c,at(96)))
        for h in (168,720,888):
            self.assertTrue(m.ready(self.c,at(h)))
            ch.collect(self.c,api,at(h))
            self.assertFalse(m.ready(self.c,at(h)))
        ages=[(ch.dt(r[0])-fixtures.T).total_seconds()/3600 for r in self.c.execute(
            "select observed from snapshots where source='data' order by observed")]
        self.assertEqual(ages,list(range(0,73,3))+[168,720,888])
        self.assertEqual(m.windows(700),(672,672,720,720))

    def test_missing_reports_and_outage(self):
        self.episode(0)
        api=fixtures.Synthetic()
        with patch.object(api,"report",return_value=[]) as reports:
            for h in (0,3,6,9,12,72,75,90,96):
                ch.collect(self.c,api,fixtures.T+timedelta(hours=h))
            self.assertEqual(reports.call_count,5*6)
        ch.setting(self.c,"monitor_status","Network unavailable")
        ch.setting(self.c,"monitor_failed",self.at.isoformat())
        self.assertFalse(m.ready(self.c,self.at+timedelta(minutes=30)))
        self.assertTrue(m.ready(self.c,self.at+timedelta(hours=1)))

    def test_import_and_gate(self):
        self.episode(0)
        ch.collect(self.c,fixtures.Synthetic(),self.at)
        path=self.folder/"studio.csv"
        path.write_text("Content,Stayed to watch (%),Swiped away (%),Watch time (hours),Returning viewers\n"+
                        fixtures.fake(0)+",65%,35%,1.5,\n")
        for _ in range(2): ch.manual(self.c,path,self.at.isoformat())
        rows=self.c.execute("select metrics from snapshots where source='studio'").fetchall()
        self.assertEqual([json.loads(r[0]) for r in rows],[dict(stayedToWatch=65,swipedAway=35,estimatedMinutesWatched=90)])
        self.c.execute("update uploads set seconds=26")
        self.assertFalse(learning.report(self.c,self.folder,self.at,ch.DEFS)["retention"])

    def test_rates(self):
        def sample(h,src,**data):
            return ((fixtures.T+timedelta(hours=h)).isoformat(),src,json.dumps(data))
        rows=[sample(0,"data",views=0),sample(1,"data",views=20),
              sample(2,"analytics-summary",views=50,subscribersGained=2,engagedViews=25,estimatedMinutesWatched=7),
              sample(3.5,"data",views=120,likes=6,comments=3),
              sample(4,"analytics-summary",views=80,engagedViews=36,estimatedMinutesWatched=10),
              sample(4,"analytics-curve",**{"0.2":1.2}),sample(5,"analytics-curve",**{"0.2":.9})]
        result=list(m.calculate(rows))
        self.assertEqual(result[1]["metrics"]["subscribersGainedPer100Views"],4)
        self.assertEqual(result[2]["metrics"]["viewsPerHour"],40)
        self.assertEqual(result[2]["metrics"]["changeInViewsPerHour"],20)
        self.assertEqual(result[2]["flags"],["acceleration"])
        self.assertEqual(result[3]["metrics"]["estimatedMinutesWatchedDelta"],3)
        self.assertEqual(result[3]["metrics"]["engagedViewsDelta"],11)
        self.assertEqual(result[4]["flags"],["retention shifted"])
