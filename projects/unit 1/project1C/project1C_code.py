# TODO: make an inventory with at least one item and an append. later, copy code into new file and plant 3 bugs


inv = {'rat':0 , 'ipad':0 , 'hope':0 , 'grok':0 }


name = input('what is your character name? ')
fingers = 3
height = input('what is your character height in feet with decimals? ')
lives = input ('is this character alive?(Y/N) ')

#funcions:___________________________________________________________________

def gameleave():
    
    leave = input ('would you like to end the game?')
    if leave == ('yes', 'y', 'Y', 'YES'):
        exit
    elif leave != ('yes', 'y', 'Y', 'YES'):
        print('staying in program')   

def ADDITM(item):

    inv[item] =+ 1
    
    return



lives = True


if lives == True and float(height) < 5.0 :
    print ( 'your character is short' )
elif lives == True and float(height) > 5.0 :
    print ( 'your character is tall' )
else: pass

#introduce character 
if lives == True :
    print ( 'welcome, ' + name + '!' )

gameleave()
#itmtoadd = input('would you like to add an item? (press enter to cancel). ')
#ADDITM(itmtoadd)


ADDITM(input('would you like to add an item? (press enter to cancel). '))

print (inv)
