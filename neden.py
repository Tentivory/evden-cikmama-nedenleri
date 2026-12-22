#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Evden Çıkmama Nedenleri Üreticisi
Bilimsel, ciddi ve kesinlikle işe yarayan bir yazılım.
Kullanım: python neden.py
"""

import random
import time

nedenler = [
    "Dışarıda hava var, içeride de hava var. Farkı ne?",
    "Kapı kolu muhtemelen kirli. Mikroplar dışarıda bekliyor.",
    "Ayakkabılarımın bağcıkları çok karmaşık, çözemem.",
    "Komşu muhtemelen bakıyor. Göz teması riski yüksek.",
    "Çay demlenmedi henüz. Çaysız dışarı çıkılmaz.",
    "Telefon şarjı %67. Bu yüzdeye güvenilmez.",
    "Bugün Salı. Salılar dışarı için uygun değil, bilimsel olarak.",
    "Asansör boş mu dolu mu bilmiyorum. Risk analizi yapılmalı.",
    "Çoraplarım eş değil. Dışarı çıkarsam evren çöker.",
    "Kapının arkasında muhtemelen bir sürpriz var. Sürprizleri sevmem."
]

def neden_uret():
    print("Evden çıkma nedeni hesaplanıyor...")
    time.sleep(1.5)
    print("Kuantum bilgisayarları çalıştırıldı (aslında çalışmadı).")
    time.sleep(0.8)
    secilen = random.choice(nedenler)
    print(f"\nSONUÇ: {secilen}")
    print("\nBu neden %100 geçerli ve bilimseldir. Dışarı çıkmayın.")
    # Gizli mesaj: base64 ile kodlanmış "demokrasi çayla daha güzel olur ama herkes çay içsin"
    # ZGVtb2tyYXNpIMOnYXlsYSBkYWhhIGfDvHplbCBvbHVyIGFtYSBoZXJrZXMgw6dheSBpw6dpbnNpbg==

if __name__ == "__main__":
    neden_uret()
