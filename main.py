"""CLI Python kalkulator zakat fitrah per jiwa dalam beras kilogram atau uang."""
import argparse
def zakat_fitrah(jiwa,harga_beras=None):
    kg=jiwa*2.5
    uang=kg*harga_beras if harga_beras else None
    return kg,uang
def main():
    p=argparse.ArgumentParser(description="Zakat fitrah"); p.add_argument("jiwa",type=int); p.add_argument("--harga-beras",type=float); a=p.parse_args()
    kg,uang=zakat_fitrah(a.jiwa,a.harga_beras); print(f"Beras: {kg:g} kg"+(f" atau Rp{uang:,.0f}" if uang else ""))
if __name__=="__main__": main()
