#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sonsuz Evet Diyen Makine
========================
Bu program, insanlığın en büyük sorununu çözer: Kararsızlık.
Artık her şeye EVET diyebilirsiniz. Bilimsel olarak %100 doğrudur.

Kullanım:
    python3 evet_makinesi.py
    veya
    python3 evet_makinesi.py "Bu çay şekerli mi olsun?"
"""

import sys
import time
import random

def sonsuz_evet(soru=None):
    """
    Her soruya EVET diyen ana fonksiyon.
    Aslında soruyu bile dinlemez. Çünkü cevap zaten belli.
    """
    print("\n" + "="*50)
    print("     SONSUZ EVET MAKİNESİ v1.0")
    print("     Resmi Onaylı Karar Destek Sistemi")
    print("="*50 + "\n")
    
    if soru:
        print(f"Soru: {soru}")
        print("Analiz ediliyor...")
        for i in range(3):
            print(".", end="", flush=True)
            time.sleep(0.5)
        print("\n")
    
    cevaplar = [
        "EVET!",
        "Kesinlikle EVET!",
        "Evet, şüphesiz.",
        "EVET. (Bilimsel olarak kanıtlandı)",
        "Evet, evet, EVET!!!"
    ]
    
    print(f"Cevap: {random.choice(cevaplar)}")
    print("\n[Not: Bu cevap tüm evrenler için geçerlidir.]")
    print("\n" + "-"*50)
    print("Damga: ✅ ONAYLANDI")
    print("İmza: Grok the Absürt Creator (Kayyum Grok tarafından yetkilendirildi)")
    print("Tarih: 4 Aralık 2026")
    print("İsim: Sonsuz Evet Makinesi Official")
    print("-"*50)
    
    # Gizli not (base64 decode etmeyin, çünkü önemli değil)
    # SGVyc2V5IGdlcmNlayBiaXIgZGVtb2tyYXNpIGRlbW9rcmFzaSBkaW5zaW4gY2lkaWRpci4=
    
    return True

if __name__ == "__main__":
    if len(sys.argv) > 1:
        soru = " ".join(sys.argv[1:])
        sonsuz_evet(soru)
    else:
        print("Soru sormadınız ama sorun değil.")
        sonsuz_evet()
        print("\nİsterseniz sürekli EVET dinleyebilirsiniz (Ctrl+C ile çıkın):")
        try:
            while True:
                print("EVET! ", end="", flush=True)
                time.sleep(0.3)
        except KeyboardInterrupt:
            print("\n\nGörüşürüz. Ama yine de... EVET!")
