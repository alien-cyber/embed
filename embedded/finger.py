# connections
# VCC  5V 
# GND GND
# TX  GPIO 15
# RX GPIO 14


# sudo raspi-config
# # Interface Options → Serial Port
# # "Would you like login shell over serial?" → NO
# # "Would you like serial port hardware enabled?" → YES
# # Reboot
# sudo reboot


# pip install pyfingerprint


from pyfingerprint.pyfingerprint import PyFingerprint
import time

def init_sensor():
    try:
        f = PyFingerprint('/dev/ttyS0', 57600, 0xFFFFFFFF, 0x00000000)
        if not f.verifyPassword():
            raise ValueError('Wrong password!')
        return f
    except Exception as e:
        print(f'Sensor init failed: {e}')
        exit(1)


def enroll(f):
    print(f'\nTemplates stored : {f.getTemplateCount()}')
    print(f'Capacity         : {f.getStorageCapacity()}')
    print('\nPlace finger on sensor...')

    while not f.readImage():
        pass
    f.convertImage(0x01)

    result = f.searchTemplate()
    if result[0] >= 0:
        print(f'Already enrolled at position #{result[0]}')
        return

    print('Remove finger...')
    time.sleep(2)

    print('Place same finger again...')
    while not f.readImage():
        pass
    f.convertImage(0x02)

    if f.compareCharacteristics() == 0:
        print('❌ Fingers do not match!')
        return

    f.createTemplate()
    pos = f.storeTemplate()
    print(f'✅ Enrolled at position #{pos}')


def search(f):
    print('\nPlace finger on sensor...')

    while not f.readImage():
        pass
    f.convertImage(0x01)

    result = f.searchTemplate()
    pos    = result[0]
    score  = result[1]

    if pos == -1:
        print('❌ Fingerprint NOT found!')
    else:
        print(f'✅ Found at position #{pos} | Score: {score}')


def delete(f, position):
    if f.deleteTemplate(position):
        print(f'✅ Template #{position} deleted!')
    else:
        print('❌ Delete failed!')


def show_menu():
    print("\n" + "=" * 35)
    print("   R305 Fingerprint Sensor Menu")
    print("=" * 35)
    print("  1. Enroll Fingerprint")
    print("  2. Search Fingerprint")
    print("  3. Delete Fingerprint")
    print("  4. Count Templates")
    print("  5. Exit")
    print("=" * 35)
    return input("Choose: ")


# Main
f = init_sensor()
print("✅ Sensor initialized!")

while True:
    choice = show_menu()

    if choice == '1':
        enroll(f)
    elif choice == '2':
        search(f)
    elif choice == '3':
        pos = int(input("Enter position to delete: "))
        delete(f, pos)
    elif choice == '4':
        print(f'Templates stored: {f.getTemplateCount()}')
    elif choice == '5':
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")


