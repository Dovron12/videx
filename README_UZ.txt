VIDEX — Android/Termux uchun boshlang‘ich loyiha

1) ZIP arxivni telefoningizga yuklab oling va Termuxda oching.
2) Termuxda loyiha papkasiga kiring.
3) Quyidagilarni bajaring:

pkg update && pkg upgrade -y
pkg install python ffmpeg -y
python -m pip install -r requirements.txt
python app.py

4) Telefon brauzerida oching:
http://127.0.0.1:5000

Eslatma:
- Bu dastlabki, telefonning o‘zida ishlaydigan sinov versiyasi.
- Telefon va Termux ishlayotgan hamda internet bor bo‘lishi kerak.
- Sayt faqat ochiq va siz yuklab olishga haqli bo‘lgan videolar uchun mo‘ljallangan.
- Private akkauntlar, login/cookie, DRM yoki boshqa kirish cheklovlarini chetlab o‘tmaydi.
- Ayrim platformalar texnik yoki xizmat shartlari sabab yuklab olishni bloklashi mumkin.
- Internetga ommaviy joylashtirish uchun alohida hosting va xavfsizlik sozlamalari kerak.
