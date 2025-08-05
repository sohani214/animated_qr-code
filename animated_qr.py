import segno
from urllib.request import urlopen

slts_qrcode=segno.make_qr("https://www.youtube.com/watch?v=hTWKbfoikeg")
nirvana_url = urlopen("https://media0.giphy.com/media/v1.Y2lkPTc5MGI3NjExbW04a2dpZGx3M3Z1eGF2bWw3aGQzbXlncnp4OWdkMGtxc2YwaG4xMCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/DyCLQGlXX3wuZ3j9GR/giphy.gif")
slts_qrcode.to_artistic(
    background=nirvana_url,
    target="animated_qrcode.gif",
    scale=5,
)
