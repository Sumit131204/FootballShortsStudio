Add-Type -AssemblyName System.Drawing
Set-Location (Resolve-Path "$PSScriptRoot/../../..")
$canvas=[System.Drawing.Bitmap]::new(1440,640)
$g=[System.Drawing.Graphics]::FromImage($canvas)
$g.InterpolationMode='HighQualityBicubic'
function Add-StillLayer($path,$x,$y,$w){

 $im=[System.Drawing.Bitmap]::FromFile((Resolve-Path $path).Path)
 $h=[int]($im.Height*$w/$im.Width)
 $g.DrawImage($im,[int]($x+$script:offset),[int]$y,[int]$w,$h)
 $im.Dispose()
}
$r='assets/characters/ronaldo_race_2026/poses'
$p='assets/characters/pele_race_1970/poses'
$k='assets/characters/angel_race_01/poses'
$o='assets/props'
$offset=0
foreach($set in 'room','training','heaven','seat'){
 $g.SetClip([System.Drawing.Rectangle]::new($offset,0,360,640))
 Add-StillLayer "assets/backgrounds/race_$set.png" 0 -40 360
 switch($set){
 'room' {
 Add-StillLayer "$o/race_board.png" 55 8 250
 Add-StillLayer "$r/siuuu.png" (-10) 137 420
 }
 'training' {
 Add-StillLayer "$o/practice_goal.png" 150 223 200
 Add-StillLayer "$o/race_cones.png" 244 447 81
 Add-StillLayer "$r/spent.png" (-50) 147 429
 }
 'heaven' {
 Add-StillLayer "$o/race_four.png" 90 42 200
 Add-StillLayer "$o/practice_goal.png" 130 222 228
 Add-StillLayer "$k/dive.png" 178 275 176
 Add-StillLayer "$o/football.png" 213 407 50
 Add-StillLayer "$p/tap.png" (-6) 225 260
 Add-StillLayer "$o/race_wisp.png" 205 467 220
 }
 'seat' {
 Add-StillLayer "$p/reply.png" (-26) 53 357
 Add-StillLayer "$o/football.png" 233 229 56
 }
 }
 $g.ResetClip();$offset+=360
}
$canvas.Save("$PSScriptRoot/staging.png",[System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose();$canvas.Dispose()



