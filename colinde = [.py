colinde = [
    {
        "titlu": "1. O, ce veste minunată!",
        "tema": "Vestește nașterea lui Iisus în Betleem și bucuria păstorilor.",
        "versuri": "O, ce veste minunată!\nÎn Betleem ni s-arată\nAstăzi s-a născut\nCel făr' de-nceput..."
    },
    {
        "titlu": "2. Steaua sus răsare",
        "tema": "Povestește despre steaua care i-a călăuzit pe cei trei magi de la Răsărit.",
        "versuri": "Steaua sus răsare\nCa o taină mare,\nSteaua strălucește\nȘi lumii vestește..."
    },
    {
        "titlu": "3. Domn, Domn să-nălțăm",
        "tema": "Un colind tradițional despre vânătorii care se întorc fără vânat pentru a-L cinsti pe Domnul.",
        "versuri": "Am plecat să colindăm,\nDomn, Domn să-nălțăm!\nCând boierii nu-s acasă,\nDomn, Domn să-nălțăm!"
    },
    {
        "titlu": "4. Astăzi s-a născut Hristos",
        "tema": "Celebrează nașterea Mântuitorului ca lumină și speranță pentru lume.",
        "versuri": "Astăzi s-a născut Hristos,\nMesia chip luminos!\nLăudați și cântați,\nȘi vă bucurați!"
    },
    {
        "titlu": "5. Florile dalbe (Sculați, gazde, nu dormiți)",
        "tema": "Îndeamnă gazdele să se trezească și să primească colindătorii cu sufletul deschis.",
        "versuri": "Sculați, gazde, nu dormiți,\nFlorile dalbe,\nCă nu-i vremea de dormit,\nFlorile dalbe..."
    },
    {
        "titlu": "6. Trei păstori se întâlniră",
        "tema": "Dialogul dintre trei păstori care hotărăsc să împletească o cunună din flori pentru Hristos.",
        "versuri": "Trei păstori se întâlniră,\nTrei păstori se întâlniră,\nRaza soarelui,\nFloarea soarelui..."
    },
    {
        "titlu": "7. Sus la poarta Raiului",
        "tema": "Descrie atmosfera sacră de la poarta Raiului în noaptea Sfântă a Nașterii.",
        "versuri": "Sus la poarta Raiului,\nPoarta Raiului,\nPaște turma Tatălui,\nTurma Tatălui..."
    },
    {
        "titlu": "8. Deschide ușa, creștine",
        "tema": "Un apel emoționant al colindătorilor care cer găzduire și aduc vestea Nașterii.",
        "versuri": "Deschide ușa, creștine,\nDeschide ușa, creștine,\nCă venim din nou la tine,\nLa mulți ani, mulți ani cu bine!"
    },
    {
        "titlu": "9. Bună dimineața la Moș Ajun",
        "tema": "Colind vesel cântat de copii în ajunul Crăciunului pentru a primi covrigi, nuci și mere.",
        "versuri": "Bună dimineața la Moș Ajun!\nNe dați ori nu ne dați?\nNe dați ori nu ne dați?\nNe dați, ne dați!"
    },
    {
        "titlu": "10. Leru-i ler (Colindița)",
        "tema": "Un colind scurt și ritmat prin care colindătorii își anunță sosirea la fereastră.",
        "versuri": "Colindița nu-i mai multă,\nSă trăiască cine-ascultă,\nSus la ceruri o-nălțăm\nȘi la gazde o-nchinăm."
    },
    {
        "titlu": "11. În orașul Viflaim",
        "tema": "Relatează călătoria Mariei și a lui Iosif și nașterea în ieslea săracă din Betleem.",
        "versuri": "În orașul Viflaim,\nVeniți, frați, să ne-nchinăm,\nCă astăzi s-a născut\nDomnul cel fără-nceput."
    },
    {
        "titlu": "12. Moș Crăciun cu plete dalbe",
        "tema": "Cântec dedicat sosirii lui Moș Crăciun încărcat cu daruri pentru copiii cuminți.",
        "versuri": "Moș Crăciun cu plete dalbe\nA sosit de prin nămeți\nȘi aduce daruri multe\nLa fetițe și băieți."
    },
    {
        "titlu": "13. Noapte de vis (Silent Night)",
        "tema": "Unul dintre cele mai cunoscute colinde internaționale, despre pacea nopții sfinte.",
        "versuri": "Noapte de vis, timp preasfânt,\nToate dorm pe pământ,\nDoar două inimi veghează,\nPruncul dulce visează..."
    },
    {
        "titlu": "14. La Viflaim colo-n jos",
        "tema": "Evocă momentul în care Fecioara Maria caută adăpost înainte de nașterea Pruncului.",
        "versuri": "La Viflaim colo-n jos,\nCerul arde luminos,\nPreacurata\nNaște astăzi pe Hristos."
    },
    {
        "titlu": "15. Iată, vin colindători",
        "tema": "Surprinde bucuria iernii și tradiția mersului cu colindul prin zăpadă.",
        "versuri": "Iată, vin colindători,\nZorile-s dalbe,\nNoaptea pe la cântători,\nZorile-s dalbe."
    }
]

def afiseaza_meniu():
    print("\n🎄 === LISTĂ DE 15 COLINDE DE CRĂCIUN === 🎄\n")
    for colind in colinde:
        print(colind["titlu"])

while True:
    afiseaza_meniu()
    alegere = input("\nIntrodu numărul colindului (1-15) pentru detalii, sau '0' pentru a ieși: ")
    
    if alegere == "0":
        print("Crăciun fericit! 🎅")
        break
        
    if alegere.isdigit() and 1 <= int(alegere) <= len(colinde):
        selectat = colinde[int(alegere) - 1]
        print("\n" + "=" * 45)
        print(f"🎵 {selectat['titlu']}")
        print(f"📖 Despre colind: {selectat['tema']}")
        print("-" * 45)
        print(selectat["versuri"])
        print("=" * 45)
        input("\nApasă Enter pentru a reveni la listă...")
    else:
        print("\n❌ Te rog introdu un număr valid între 1 și 15.")
