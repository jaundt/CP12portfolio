

inventory = {}

playername = ()
choice1 = ()

#functions
def hello(nm):
    print (nm + ' is an exquisite name...')

def c1(c):
    if c == '1':
        print('your soul festers, and for your life a premature end.')
        quit
    elif c == '2':
        print('you push through like the others before you. your soul faithful and true, soaked in light, the first test has been a success. ')
    
def ADDITEM(item):

    inventory[item] =+ 1
    
    return

def invCHK():
    print(inventory)

print ('welcome')
playername = input("what is your character's name? ")
hello(playername)

print("your story starts in a dark prescence devoid of natural law. the piercing stare of the unknown terrfies you. after all, what could be lurking behind the curtain of illusion? you can't feel your body anymore, but you hear an oscillating high-pitch tone. somehow, it calms you.")
print('for now, you have got little choices... what are you going to do? ')
print("1. linger in the pit   2. attempt to move your body regardless of your disposition to cry out of fear")

choice1 = input()

c1(choice1)
    #if c1 ^ passes (you choose 2), the script continues. not sure what the consequences for this might be but i'll go with it to mobilize the story


print('you feel yourself shifting into place like a puzzle. as it was always meant to be. and suddenly... you begin to see light. farmth fills you. you can now feel your body, but something is amiss. your eyes will not open. even having just surfaced, it feels wrong. But you have hope.')

ADDITEM('HOPE')
print('HOPE added to inventory.')

