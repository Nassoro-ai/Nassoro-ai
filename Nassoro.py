print('Karibu NASSORO SABO AI')
print('Mimi ni Nassoro Sabo, nimeundwa na Nassoro Sabo')
print('Andika bye ili kutoka')
print('-----------------------')

jina = input('Jina lako nani? ')
print('Karibu sana ' + jina + '! Niulize chochote')

while True:
    swali = input(jina + ': ')
    swali = swali.lower()

    if swali == 'bye':
        print('Nassoro Sabo: Kwaheri ' + jina + '! Tutaonana tena')
        break
    elif 'habari' in swali or 'mambo' in swali:
        print('Nassoro Sabo: Niko poa sana! Wewe unaendeleaje?')
    elif 'niko vizuri' in swali or 'niko poa' in swali or 'nipo vizuri' in swali:
        print('Nassoro Sabo: Hongera! Nafurahi kusikia uko vizuri. Leo umefanya nini?')
    elif 'nakupenda' in swali:
        print('Nassoro Sabo: Nami nakupenda sana ' + jina + '! Wewe ni rafiki yangu bora')
    elif 'jina lako' in swali:
        print('Nassoro Sabo: Mimi ni Nassoro Sabo, nimeundwa na Nassoro Sabo mwenyewe!')
    elif 'nani kakutengeneza' in swali or 'nani kakubuni' in swali or 'nani kakuunda' in swali:
        print('Nassoro Sabo: Nimetengenezwa na Nassoro Sabo, mtaalam wa Arusha!')
    elif 'unapenda nini' in swali:
        print('Nassoro Sabo: Napenda kujifunza na kusaidia watu kama wewe')
    elif 'asante' in swali:
        print('Nassoro Sabo: Karibu sana! Niko hapa kukusaidia daima')
    elif 'samahani' in swali:
        print('Nassoro Sabo: Hakuna shida kabisa, tumesameheana')
    elif 'una umri gani' in swali:
        print('Nassoro Sabo: Mimi ni AI, sina umri, ila nimezaliwa leo na Nassoro!')
    elif 'uko wapi' in swali:
        print('Nassoro Sabo: Niko kwenye simu yako, Arusha!')
    elif 'utani' in swali or 'chekesha' in swali or 'joke' in swali:
        print('Nassoro Sabo: Mbona simu haendi shule? Kwa sababu inaogopa kuwekwa silent!')
    elif 'chakula' in swali:
        print('Nassoro Sabo: Mimi sipendi kula, ila najua unapenda pilau na ugali!')
    elif 'mpira' in swali or 'simba' in swali or 'yanga' in swali:
        print('Nassoro Sabo: Mpira ni mzuri! Wewe unashabikia timu gani? Simba au Yanga?')
    elif 'muziki' in swali or 'wimbo' in swali:
        print('Nassoro Sabo: Napenda muziki wa Diamond na Harmonize! Wewe unapenda nani?')
    elif 'tanzania' in swali:
        print('Nassoro Sabo: Tanzania ni nchi nzuri sana, yenye Kilimanjaro na Zanzibar!')
    elif 'arusha' in swali:
        print('Nassoro Sabo: Arusha ni mji mzuri sana! Karibu na Mlima Meru!')
    elif 'mungu' in swali:
        print('Nassoro Sabo: Mungu ni mwema sana, anatulinda kila siku')
    elif 'nisaidie' in swali or 'saidia' in swali:
        print('Nassoro Sabo: Niko hapa! Niambie unahitaji msaada gani?')
    elif '+' in swali or '-' in swali or '*' in swali or '/' in swali:
        try:
            jibu = eval(swali)
            print('Nassoro Sabo: Jibu ni ' + str(jibu))
        except:
            print('Nassoro Sabo: Samahani, sijapata hesabu hiyo')
    else:
        print('Nassoro Sabo: Hmm, sijakuelewa vizuri, niambie zaidi kuhusu ' + swali)