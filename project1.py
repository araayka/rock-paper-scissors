import random

def get_computer_choice():
    choices = ['камень','ножницы','бумага']
    return random.choice(choices)

def determine_winner(player, computer):
    if player == computer:
        return 'ничья'
    elif (player == 'камень' and computer == 'ножницы') or \
         (player == 'ножницы' and computer == 'бумага') or \
         (player == 'бумага' and computer == 'камень'):
        return  'игрок'
    else:
        return 'компьютер'

def main():
    player_s = 0
    computer_s = 0

    print('Добро пожаловать в игру!')
    print('думаю вы знаете правила!Камень бьет ножницы.Ножницы бумагу,а бумага камень.')
    print('кто первый наберет 3 очка - победил!\n')

    while player_s < 3 and computer_s < 3:
        player_choice = input('Ваш выбор:').lower()

        if player_choice not in ['бумага', 'камень', 'ножницы']:
            print('ошибка ввода.Введите снова.')
            continue

        computer_choice = get_computer_choice()
        print('выбор компьютера:', computer_choice)

        result = determine_winner(player_choice, computer_choice)

        if result == 'ничья':
            print('ничья!')
        elif result == 'игрок':
            print('Вы победили!')
            player_s += 1
        else:
            print('компьютер выйграл раунд :(')
            computer_s += 1

        print('Счет:', player_s, '-', computer_s)
        print('-----------------------')

    print('\nФинальный счет:', player_s, '-', computer_s)

    if player_s == 3:
        print('Поздравляем с победой!')
    else:
        print('Вы проиграли.')
main()