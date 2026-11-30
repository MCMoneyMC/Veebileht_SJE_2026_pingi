def arvuta_puuduvad_hinded(läbitud_hinnete_summa_kaalutud, kogu_ainepunktide_summa, puuduvad_ained, soovitud):
    sobivad = []
    
    kaalutud_lävend = soovitud * kogu_ainepunktide_summa
    for i in range(len(puuduvad_ained)):
        sobiv_hinne = leia_vähim_võimalik(läbitud_hinnete_summa_kaalutud, puuduvad_ained[i:], kaalutud_lävend)

        if sobiv_hinne == -1:
            return -1
        
        sobivad.append((sobiv_hinne, puuduvad_ained[i]))
        läbitud_hinnete_summa_kaalutud += sobiv_hinne * puuduvad_ained[i]

    uus_keskmine = int(läbitud_hinnete_summa_kaalutud/kogu_ainepunktide_summa*100)/100
    return [sobivad, uus_keskmine]

def leia_vähim_võimalik(läbitud_hinnete_summa_kaalutud, puuduvad_ained, kaalutud_lävend):
    for hinne in range(1, 6):
        if kontrolli_hinde_sobivust(hinne, läbitud_hinnete_summa_kaalutud, puuduvad_ained, kaalutud_lävend):
            return hinne
    return -1

def kontrolli_hinde_sobivust(hinne, läbitud_hinnete_summa_kaalutud, puuduvad_ained, kaalutud_lävend):
    uus_hinne_kaalutud = hinne * puuduvad_ained[0]

    if len(puuduvad_ained) != 1:
        maksimaalsed_läbimata_hinded = 5 * sum(puuduvad_ained[1:])
    else:
        maksimaalsed_läbimata_hinded = 0

    uus_kaalutud_summa = läbitud_hinnete_summa_kaalutud + uus_hinne_kaalutud + maksimaalsed_läbimata_hinded
    return uus_kaalutud_summa >= kaalutud_lävend

def kategoriseeri_väljund(hinded_mahud_keskmine):
    väljund = dict()
    for hinne, maht in hinded_mahud_keskmine[0]:
        if maht not in väljund.keys():
            väljund[maht] = [hinne]
        else:
            väljund[maht].append(hinne)
    väljund["keskmine"] = hinded_mahud_keskmine[1]
    return väljund

def vormista_väljund(väljund):
    hinded_tähtedena = ["F", "E", "D", "C", "B", "A"]
    väljund_sõne = "Et saavutada lävend peaksid läbima ained vähemalt järgmiste hinnetega:"
    keskmine = väljund.pop("keskmine")
    for maht in sorted(väljund.keys(), reverse=True):
        hinded = väljund[maht]
        hinded_str = ", ".join(str(hinded_tähtedena[hinne]) for hinne in hinded)
        if maht == int(maht):
            maht = int(maht)
        väljund_sõne += f"\n{maht} EAP ained: {hinded_str}."
    väljund_sõne += f"\nSee annab kokku keskmise hinde vähemalt {keskmine}."
    return väljund_sõne

def kalkulaator(hinded_list, ainepunktid_list, soovitud):
    kaalutud_hinnete_summa = 0
    puuduvad_ained = []

    for i in range(len(hinded_list)):
        hinne = hinded_list[i]
        maht = ainepunktid_list[i]
        if hinne != '':
            kaalutud_hinnete_summa += hinne * maht
        else:
            puuduvad_ained.append(maht)

    if puuduvad_ained == []:
        if int(kaalutud_hinnete_summa / sum(ainepunktid_list) * 100) / 100 >= soovitud:
            return "Soovitud hinne on juba saavutatud."
        else:
            return "Soovitud hinnet pole võimalik saavutada."

    hinded_mahud_keskmine = arvuta_puuduvad_hinded(kaalutud_hinnete_summa, sum(ainepunktid_list), puuduvad_ained, soovitud)

    if hinded_mahud_keskmine == -1:
        return "Soovitud hinnet pole võimalik saavutada."
    else:
        sobivad_hinded_mahud_keskmine = kategoriseeri_väljund(hinded_mahud_keskmine)

    return vormista_väljund(sobivad_hinded_mahud_keskmine)
