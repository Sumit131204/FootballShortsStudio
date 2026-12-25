Add-Type -AssemblyName System.Drawing
Set-Location (Resolve-Path "$PSScriptRoot/../../..")
$canvas=[System.Drawing.Bitmap]::new(1100,920)
$g=[System.Drawing.Graphics]::FromImage($canvas)
$g.Clear([System.Drawing.Color]::FromArgb(216,237,220))
$g.InterpolationMode='HighQualityBicubic'
$ball=[System.Drawing.Bitmap]::FromFile((Resolve-Path assets/props/football.png).Path)
$items=Get-Content "$PSScriptRoot/anchors.json" -Raw | ConvertFrom-Json
$i=0
foreach($key in 'shoot','tap','heel','seatedkick'){
 $id=if($key -eq 'shoot'){'ronaldo_race_2026'}else{'pele_race_1970'}
 $im=[System.Drawing.Bitmap]::FromFile((Resolve-Path "assets/characters/$id/poses/$key.png").Path)
 $x=($i%2)*550+10;$y=[int][math]::Floor($i/2)*460+10
 $a=$items.$key.ball
 $g.DrawImage($ball,($x+$a[0]-$a[2]),($y+$a[1]-$a[2]),(2*$a[2]),(2*$a[2]))
 $g.DrawImageUnscaled($im,$x,$y)
 $im.Dispose();$i++
}
$canvas.Save("$PSScriptRoot/contacts.png",[System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose();$canvas.Dispose();$ball.Dispose()
