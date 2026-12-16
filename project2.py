 

name1 = input("pleas enter player1's name:   ")

name2 = input("pleas enter player2's name:   ")



def create_board (rows = 6 , cols = 7 , empty = "."): # ساخت برد بازی

    return [[ empty for i in range (cols)] for i in range (rows)]




def print_board ( board):
    """ردیف و ستون را  میگیرد و برد بازی را چاپ میکند در هر مرحله مورد نیازپس از فراخوانی برد بروز شده را چاپ میکند"""                   

    cols =len(board[0])

    col_number = "  " + " ".join(str(col) for col in range(cols) )
    print( col_number)

    print( "  " + "-" * (cols * 2 - 1))

    for row in board :
        print( "| " + " ".join(row) + " |" )


    print( "  " + "-" * (cols * 2 - 1))


 

def drop_piece (board , col , symbol):
    """چک میکند اگر ستون مورد نظر خالی باشد نماد بازیکن را در آن میگذارد"""
    for row in range (len(board) - 1 , -1 , -1):

        if board [row][col] == ".":
            board [row][col] = symbol
            return True

    return False



def con_win (board ,rows , cols , symbol):
    """همه 4 جهتی که در صورت ایجاد دوز بازیکن برنده میشود را بررسی میکند"""
    for r in range(rows): #خط افقی
        for c in range(cols - 3):
            if( symbol ==  board [r][c] ==  board [r][c + 1] ==  board [r][c + 2] ==  board [r][c + 3]):
                return True
            
    for r in range(rows - 3): #خط عمودی
        for c in range(cols):
            if( symbol ==  board [r][c] ==  board [r + 1][c ] ==  board [r + 2][c] ==  board [r + 3][c]):
                return True

    for r in range(rows - 3):#خط مورب 
        for c in range(cols - 3):
            if( symbol ==  board [r][c] ==  board [r + 1][c + 1] ==  board [r + 2][c + 2] ==  board [r + 3][c + 3]):
                return True

    for r in range(3 , rows):#خط مورب 
        for c in range(cols - 3):
            if( symbol ==  board [r][c] ==  board [r - 1][c + 1] ==  board [r - 2][c + 2] ==  board [r - 3][c + 3]):
                return True

    return False


    
def is_board_full (board): # چک کردن پر شدن برد بازی
    return all(block != "." for block in board[0])





def player_move (board ,current_player , symbol):
    """ورودی ستون کاربر را گرفته و بعد از درستی سنجی و به شرط پر نبودن ستون .مهره کاربر را در آن میگذارد"""


    while True :
        choose_col = input(f"\n\n{current_player}  ({symbol}) enter col (0 _ 6)") 

        try:
            col = int(choose_col)
        except ValueError :
            print("try again")
            continue

        if not(0 <= col <= 6):
            print("try again")
            continue

        if not drop_piece (board , col , symbol):
            print("try again")
            continue

        break



def play_game ():
    """اطلاعات ساخت برد بازی را میگیرد و آ« را میسازد و دیگر مراحل بازی را پیش میبرد"""
    rows = 6
    cols = 7
    board = create_board(rows , cols , ".") # ساخت برد

    players = [(name1 , "X") , (name2 , "O")] # نسبت دادن نماد به هر بازیکن
    turn_index = 0 # اندیس برای نوبت دهی هر بازی

    while True :
        current_name , current_symbol = players[turn_index % 2] # نوبت دهی و  انجام نوبت
        print_board(board)

        player_move(board , current_name , current_symbol)


        if con_win(board, rows, cols, current_symbol ): # شرط برد
            print_board(board)
            print(f"{current_name} {current_symbol} you WON")
            break

        if is_board_full(board): # شرط مساوی و پایان بازی
            print_board(board)
            print("the game was tied . ")
            break

        turn_index += 1 # تغییر نوبت

play_game()






    
        






 
