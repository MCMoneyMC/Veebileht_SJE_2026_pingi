def puuduvate_ainete_leidja(hinnete_summa, ainepunktide_summa, puuduvad_ained, hinded, ainepunktid):

    for i in range(len(hinded)):
            if hinded[i] != '':
                """
                Kaalutud keskmise arvutamisel tuleb aga arvesse võtta ka ainepunktide arv (hinne x ainepunktid), mis tuleb läbi jagada ainepunktide koguarvuga.
                    
                link: https://ut.ee/et/sisu/keskmine-hinne
                """
                #print(i)
                #print(hinded[i], 'hinded')
                #print(ainepunktid[i], 'ainepunktid')
            
                hinnete_summa += hinded[i] * ainepunktid[i]
                ainepunktide_summa += ainepunktid[i]
            
                #print(hinnete_summa)
                #print(ainepunktide_summa)
            else:
                """
                kui hinne on tühi, siis läheb siia
                """
                puuduvad_ained.append(ainepunktid[i])
                #print(i, 'puuduvad_ained')

    #print(hinnete_summa, 'hinnete_summa')
    #print(ainepunktide_summa, 'ainepunktide_summa')

    return hinnete_summa, ainepunktide_summa, puuduvad_ained

def puuduvate_hinde_arvutaja(hinnete_summa, ainepunktide_summa, puuduvad_ained, soovitud):

    #print(ainepunktide_summa, 'ainepunktide_summa')
    if puuduvad_ained == []:
        keskmine = int((hinnete_summa / ainepunktide_summa) * 10) / 10
        if keskmine >= soovitud:
            return "soovitud hinne on juba saavutatud"
        else:
            return "soovitud hinne pole võimalik saada"

    puuduvad_ainepunktide_summa = sum(puuduvad_ained)
    kogu_ainepunktide_summa = ainepunktide_summa + puuduvad_ainepunktide_summa
        #print(hinnete_summa, 'hinnete_summa')
        #print(ainepunktide_summa, 'ainepunktide_summa')
        #print(puuduv_ainepunkt, 'puuduv_ainepunkt')
    
        # Ei tea kas mulle see nimi meeldib, aga vaatan hiljem
        # Lisame siia jäerjendi, kus on nii palju "5" kui on puuduvaid aineid / hindeid, et saaks järgmises looppis neid muuta.
    kontroll_hinded = [5] * len(puuduvad_ained)
    
    sobivad = []
    
    for i in range(len(kontroll_hinded)):
        kontroll_hinded[i] = 1
    
            #print(i, 'i')
            #print(kontroll_hinded[i], 'kontroll_hinded[i]')
    
        while kontroll_hinded[i] < 6:
            kontroll_summa = hinnete_summa
            kontroll_hinnete_ainepunktid = []
    
                #print(kontroll_hinded[i], 'kontroll_hinded[i]')
                #print(counter, 'counter')
    
            for j in range(len(puuduvad_ained)):
                kontroll_summa += kontroll_hinded[j] * puuduvad_ained[j]
                kontroll_hinnete_ainepunktid.append(puuduvad_ained[j])
                    #print(kontroll_hinded[j], puuduvad_ained[j])
                    #print(ainepunktid[puuduvad_ained[j]])
    
            keskmine = int((kontroll_summa / kogu_ainepunktide_summa) * 10) / 10
    
            #print(kontroll_hinded[i], 'kontroll_hinded[i]')
    
            if keskmine >= soovitud:
                    #print(keskmine, 'keskmine', kontroll_summa, 'kontroll_summa')
                sobivad = list(zip(kontroll_hinded, kontroll_hinnete_ainepunktid))
                break
            elif kontroll_hinded[i] == 5:
                break
            else:
                kontroll_hinded[i] += 1
    
        #print(kontroll_summa, 'kontroll_summa', keskmine)
    
    if not sobivad:
            #print(kontroll_hinded, 'kontroll_hinded')
        return "soovitud hinne pole võimalik saada"
    
        #print(väiksem_summa, 'väiksem_summa')
    return sobivad

def semestri_arvutaja(hinded, ainepunktid, soovitud):

    if not ainepunktid:
        return "Ainepunktid puuduvad"

    hinnete_summa = 0
    ainepunktide_summa = 0
    puuduvad_ained = []
    
    hinnete_summa, ainepunktide_summa, puuduvad_ained = puuduvate_ainete_leidja(hinnete_summa, ainepunktide_summa, puuduvad_ained, hinded, ainepunktid)

    return puuduvate_hinde_arvutaja(hinnete_summa, ainepunktide_summa, puuduvad_ained, soovitud)

"""
siia lisame frontist aine hinded, ainepunktid ja soovitud hinne (semestri vaade)
"""
hinded = ['', '']
ainepunktid = [6, 6]
soovitud = 5
print(semestri_arvutaja(hinded, ainepunktid, soovitud))

hinded = [5, 5, 5]
ainepunktid = [6, 6, 6]
soovitud = 4

print(semestri_arvutaja(hinded, ainepunktid, soovitud))

hinded = ['', '', '', '', '', '', '', '', '', '', '', '']
ainepunktid = [6, 6, 6, 6, 3, 3, 6, 6, 6, 6, 3, 3]
soovitud = 4

print(semestri_arvutaja(hinded, ainepunktid, soovitud))

hinded = [3, '', '', '']
ainepunktid = [6, 3, 3, 6]
soovitud = 4

print(semestri_arvutaja(hinded, ainepunktid, soovitud))

hinded = ['', '']
ainepunktid = []
soovitud = 2
print(semestri_arvutaja(hinded, ainepunktid, soovitud))

def õppekava_arvutaja(hinded_list, ainepunktid_list, soovitud):

    if not ainepunktid_list:
        return "Ainepunktid puuduvad"

    hinnete_summa = 0
    ainepunktide_summa = 0
    puuduvad_ained = []

    for hinded, ainepunktid in zip(hinded_list, ainepunktid_list):
        hinnete_summa, ainepunktide_summa, puuduvad_ained = puuduvate_ainete_leidja(hinnete_summa, ainepunktide_summa, puuduvad_ained, hinded, ainepunktid)

    return puuduvate_hinde_arvutaja(hinnete_summa, ainepunktide_summa, puuduvad_ained, soovitud)


"""
siia lisame frontist aine hinded, ainepunktid ja soovitud hinne (õppekava vaade)
"""

hinded_list = [[4, 4, 4], [5, 2, 5], [5, 5, 1, 3]]
ainepunktid_list = [[6, 6, 6], [6, 6, 6], [6, 6, 6, 3]]
soovitud = 3

print(õppekava_arvutaja(hinded_list, ainepunktid_list, soovitud))

hinded_list = [[1, '', ''], [5, '', ''], [5, 5, '', '']]
ainepunktid_list = [[6, 6, 6], [6, 6, 6], [6, 6, 6, 3]]
soovitud = 5

print(õppekava_arvutaja(hinded_list, ainepunktid_list, soovitud))

hinded_list = [['', '', '', '', '', ''], ['', '', '', '', '', '']]
ainepunktid_list = [[6, 6, 6, 6, 3, 3], [6, 6, 6, 6, 3, 3]]
soovitud = 4

print(õppekava_arvutaja(hinded_list, ainepunktid_list, soovitud))