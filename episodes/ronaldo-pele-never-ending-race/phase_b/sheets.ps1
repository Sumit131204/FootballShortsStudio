Add-Type -AssemblyName System.Drawing
Set-Location (Resolve-Path "$PSScriptRoot/../../..")
function New-ReviewSheet($name,$paths,$cols,$width,$height,$faces) {
 $canvas=[System.Drawing.Bitmap]::new($width*$cols,$height*[int][math]::Ceiling($paths.Count/$cols))
 $g=[System.Drawing.Graphics]::FromImage($canvas)
 $g.Clear([System.Drawing.Color]::FromArgb(244,240,226))
 $g.InterpolationMode='HighQualityBicubic'
 $i=0
 foreach($p in $paths){
  $im=[System.Drawing.Bitmap]::FromFile((Resolve-Path $p).Path)
  $rect=[System.Drawing.Rectangle]::new(0,0,$im.Width,$im.Height)
  if($faces){
    $rect= [System.Drawing.Rectangle]::new(0,0,$im.Width,[int]($im.Height*0.52))
    if($p -match 'hero|confusion|dive|siuuu|jump|pickup|spent|kneel'){$rect.Height=[int]($im.Height*0.8)}
  }
  $scale=[math]::Min(($width-8)/$rect.Width,($height-8)/$rect.Height)
  $w=[int]($scale*$rect.Width);$h=[int]($scale*$rect.Height)
  $x=($i%$cols)*$width+($width-$w)/2;$y=[math]::Floor($i/$cols)*$height+($height-$h)/2
  $g.DrawImage($im,[System.Drawing.Rectangle]::new($x,$y,$w,$h),$rect,[System.Drawing.GraphicsUnit]::Pixel)
  $im.Dispose();$i++
 }
 $canvas.Save("$PSScriptRoot/$name.png",[System.Drawing.Imaging.ImageFormat]::Png);$g.Dispose();$canvas.Dispose()
}
$cast= @('ronaldo_race_2026','pele_race_1970','angel_race_01')
$all=@()
foreach($id in $cast){
 $poses=Get-Content "assets/characters/$id/poses.json" -Raw | ConvertFrom-Json
 $paths=@($poses.PSObject.Properties.Value.path);$all+=$paths
 New-ReviewSheet $id $paths 4 230 300 $false
}
New-ReviewSheet 'expressions' $all 6 184 150 $true
New-ReviewSheet 'characters' @($cast | ForEach-Object {"assets/characters/$_/master/front.png"}) 3 300 430 $false
New-ReviewSheet 'backgrounds' @('room','training','heaven','seat' | ForEach-Object {"assets/backgrounds/race_$_.png"}) 4 246 460 $false
New-ReviewSheet 'objects' @((Get-ChildItem assets/props/race_*.png).FullName+'assets/props/football.png'+'assets/props/practice_goal.png') 5 200 164 $false

