# [EN]
## Why/how?
This Python script listens to a serial port and pulls a CM108B's (or any compatible chip) GPIO3 pin high when the serial port's CTS (Clear to Send) is asserted, and low when it's cleared.

Older ham radio software do not support a PTT activated by one of the GPIO pin of a CM108B chip (MMSSTV, which I love, is such an example). Another use case is getting around the CM108B PTT limitations of hamlib on Windows.

## You'll need:
1) A virtual serial port. I'm using Free Virtual Serial Ports on Windows (https://freevirtualserialports.com/), com0com is also an acceptable software.
2) hidapi library for Python (https://github.com/trezor/cython-hidapi/)
Note: Even if I use Windows, this should work on Linux and MacOS.

## How to use
On your TX software, set the TX serial PTT on the first port of the virtual COM port pair.

Launch the Python script. Simplest example, set the listener for a CM108B chip (default), on the COM7 serial port:

	python listener.py -s COM7
   
You can also set the chip type (CM108AH, CM119A, CM119B, CM108B, AIOC):

	python listener.py -d AIOC -s COM7
   
Or directly the PID & VID :

	python listener.py -v 0D8C -d 0012 AIOC -s COM7
   
You can now use your TX software normally.

## Limitations/Issues
- Legacy chips (CM108/CM109/CM119) and JMTek chips (SSS1621 & SSS1623) are not yet supported by the chip parameter due to unavailable documentation. You'll have to directly use the VID & PID parameters.

73, F4JNT


# [FR]
## Pourquoi/Comment?
Ce script Python écoute un port série et met la broche GPIO3 d'un CM108B (ou toute puce compatible) à l'état haut quand un signal CTS est reçu, à l'état bas lorsque il est arrêté.

Les logiciels radioamateurs anciens ne prennent pas en charge les PTT activés à partir d'une broche GPIO d'une puce CM108 (par exemple, MMSSTV que j'aime beaucoup). Une autre utilisation possible de ce script est pour contourner les limitation de la gestion du PTT CM108 avec hamlib sur Windows.

## Vous aurez besoin:
1) D'un port série virtuel. J'utilise Free Virtual Serial Ports sur Windows (https://freevirtualserialports.com/), com0com est une bonne alternative.
2) De la bibliothéque hidapi pour Python (https://github.com/trezor/cython-hidapi/)
Note: Même si j'utilise Windows, cela devrait marcher sur Linux et MacOS.

## Comment s'en servir
Sur votre logiciel TX, paramétrez le PTT série sur le premier port de la paire de ports virtuels.

Lancer le script python. Exemple le plus simple, avec une puce CM108B (par défaut) et une écoute sur le port série COM7:

    python listener.py -s COM7
   
Vous pouvez également choisir le type de puce (CM108AH, CM119A, CM119B, CM108B, AIOC):

	python listener.py -d AIOC -s COM7
   
Ou directement paramètrer le PID et le VID :

	python listener.py -v 0D8C -d 0012 AIOC -s COM7
   
Lancer le script Python.
Vous pouvez désormais utiliser votre logiciel TX comme d'habitude.

## Limitations/Soucis
- Les vieilles puces (CM108/CM109/CM119) ainsi que les puces JMTek (SSS1621 & SSS1623) ne sont pas encore supportées à cause de la vieille documentation. Vous devrez directement utiliser les paramètres VID & PID.


73, F4JNT
