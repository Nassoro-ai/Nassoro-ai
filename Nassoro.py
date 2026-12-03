print('Karibu GYAKIE 2 AI')
print('Mimi ni Nassoro AI, nimeundwa na Nassoro Sabo')
print('Andika bye ili kutoka')
print('-----------------------')

jina = input('Jina lako nani? ')
print('Karibu sana ' + jina + '! Niulize chochote')

while True:
    swali = input(jina + ': ')
    swali = swali.lower()

    if swali == 'bye':
        print('GYAKIE 2: Kwaheri ' + jina + '! Tutaonana tena')
        break
    elif 'habari' in swali or 'mambo' in swali:
        print('GYAKIE 2: Niko poa sana! Wewe unaendeleaje?')
    elif 'jina lako' in swali:
        print('GYAKIE 2: Mimi ni GYAKIE 2, nimeundwa na Nassoro Sabo')
    elif 'nani kakutengeneza' in swali or 'nani kakubuni' in swali:
        print('GYAKIE 2: Nimetengenezwa na Nassoro Sabo, mtaalam wa Arusha!')
    elif 'unapenda nini' in swali:
        print('GYAKIE 2: Napenda kujifunza na kusaidia watu')
    elif 'asante' in swali:
        print('GYAKIE 2: Karibu sana! Niko hapa kukusaidia')
    elif 'samahani' in swali:
        print('GYAKIE 2: Hakuna shida kabisa')
    elif 'una umri gani' in swali:
        print('GYAKIE 2: Mimi ni AI, sina umri, ila nimezaliwa leo!')
    elif 'uko wapi' in swali:
        print('GYAKIE 2: Niko kwenye simu yako, Arusha!')
    elif 'hesabu' in swali or '+' in swali or '-' in swali:
        print('GYAKIE 2: Andika hesabu mfano 2+2, nita kujibu')
        try:
            jibu = eval(input('Hesabu: '))
            print('GYAKIE 2: Jibu ni ' + str(jibu))
        except:
            print('GYAKIE 2: Samahani, sijapata hesabu hiyo')
    elif 'tanzania' in swali:
        print('GYAKIE 2: Tanzania ni nchi nzuri sana, yenye Kilimanjaro na Zanzibar!')
    elif 'mungu' in swali:
        print('GYAKIE 2: Mungu ni mwema sana')
    else:
        print('GYAKIE 2: Nimekuelewa, niambie zaidi kuhusu ' + swali)