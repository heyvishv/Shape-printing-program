## login menu
print("""
▐▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▌
▐ _ _  __        _______ _     ____ ___  __  __ _____   _ _ ▌
▐| | | \ \      / / ____| |   / ___/ _ \|  \/  | ____| | | |▌
▐| | |  \ \ /\ / /|  _| | |  | |  | | | | |\/| |  _|   | | |▌
▐|_|_|   \ V  V / | |___| |__| |__| |_| | |  | | |___  |_|_|▌
▐(_|_)    \_/\_/  |_____|_____\____\___/|_|  |_|_____| (_|_)▌
▐▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▌
\n\n\n""")

username = "shapes"
password = "123"


while True:
    u = str(input("{:=>70}".format(">  \033[1mENTER THE USERNAME :\033[0m ")))
    print()
    p = input("{:=>70}".format(">  \033[1mENTER THE PASSWORD :\033[0m "))
    print()
    print()
    if u == username and p == password:
        print("{:^90}".format("\033[1;4;34m!!! LOGIN SUCCESSFUL IN THE BINARY SHAPE PRINTING !!!\033[0m\n\n"))
        break
    else:
        print("{:-^100}".format("\033[1;4;31m!!! TRY AGAIN !!!\033[0m"))
    print()
    print()

# ===== MAIN LOOP =====
while True:
    print("{:>65}".format("\033[1;4;95mWHAT DO YOU WANT TO PRINT ?\033[0m"))
    print()
    print("{:>54}".format("\033[1;34m1. SQUARE\033[0m"))
    print("{:>54}".format("\033[1;31m2. CIRCLE\033[0m"))
    print("{:>57}".format("\033[1;33m3. RECTANGLE\033[0m"))
    print("{:>56}".format("\033[1;32m4. TRIANGLE\033[0m"))
    print("{:>57}".format("\033[1;96m5. PRINT ALL\033[0m"))
    print("{:>51}".format("\033[1;4m6. EXIT\033[0m"))
    print()

    choice = input("{:>57}".format("\033[1mCHOOSE FROM (1~6): \033[0m"))
    print()
    if choice == "6":
        print("{:>40} {:>45}".format("\033[1;35m!!!! EXITED !!!\033[0m\n","\033[1;4;34m--- THANKYOU --- \033[0m"))
        break

    print("{:>63}".format("\033[1;4mHOW DO YOU WANT IT PRINTED\033[0m\n"))
    print("{:>52}".format("\033[1m1. ONLY BINARY"))
    print("{:>72}".format("\033[1m2. BINARY \033[0m + \033[1;96mCOLOUR\033[0m"))
    print("{:>63}".format("\033[1m3. SHAPE IN SQUARE FRAME "))
    print()
    style = input("{:>49}".format("CHOOSE FROM (1~3): "))
    print()

    PAD = 2

    # ===== SQUARE =====
    if choice == "1" or choice == "5":
        print("{:>57}".format("\033[1;4mSQUARE\033[0m"))
        size = 10
        if style == "3":

            inner_w = size
            inner_h = size
            frame_w = inner_w + 2*PAD 
            frame_h = inner_h + 2*PAD

            print("\033[34m" + "#" * (frame_w*2 + 2) + "\033[0m")
            for i in range(frame_h):
                line = "\033[34m#\033[0m"
                for j in range(frame_w):
                    if PAD <= i < PAD+inner_h and PAD <= j < PAD+inner_w:
                        si = i - PAD
                        sj = j - PAD
                        num = (si + sj) % 2
                        line += str(num) + " "
                    else:
                        line += "  "
                line += "\033[34m#\033[0m"
                print(line)
            print("\033[34m" + "#" * (frame_w*2 + 2) + "\033[0m")
        else:
            for i in range(size):
                row = ""
                for j in range(size):
                    num = (i + j) % 2
                    if style == "2":
                        row += "\033[34m" + str(num) + "\033[0m "
                    else:
                        row += str(num) + " "
                print(row)

    # ===== CIRCLE =====
    if choice == "2" or choice == "5":
        print("{:>57}".format("\033[1;4mCIRCLE\033[0m"))
        radius = 6
        if style == "3":

            inner_w = 2*radius + 1
            inner_h = 2*radius + 1
            frame_w = inner_w + 2*PAD
            frame_h = inner_h + 2*PAD

            print("\033[31m" + "#" * (frame_w*2 + 2) + "\033[0m")
            for I in range(frame_h):
                line = "\033[31m#\033[0m"
                for J in range(frame_w):
                    ii = I - PAD - radius
                    jj = J - PAD - radius
                    if (-radius <= ii <= radius) and (-radius <= jj <= radius) and (ii*ii + jj*jj < radius*radius - 5):
                        val = (ii + jj) % 2
                        line += str(val) + " "
                    else:
                        line += "  "
                line += "\033[31m#\033[0m"
                print(line)
            print("\033[31m" + "#" * (frame_w*2 + 2) + "\033[0m")
        else:
            for i in range(-radius, radius + 1):
                row = ""
                for j in range(-radius, radius + 1):
                    if i * i + j * j < radius * radius - 5:
                        val = (i + j) % 2
                        if style == "2":
                            row += "\033[31m" + str(val) + "\033[0m "
                        else:
                            row += str(val) + " "
                    else:
                        row += "  "
                print(row)

    # ===== RECTANGLE =====
    if choice == "3" or choice == "5":
        print("{:>57}".format("\033[1;4mRECTANGLE\033[0m"))
        rows = 6
        cols = 14
        if style == "3":
            inner_w = cols
            inner_h = rows
            frame_w = inner_w + 2*PAD
            frame_h = inner_h + 2*PAD

            print("\033[33m" + "#" * (frame_w*2 + 2) + "\033[0m")
            for i in range(frame_h):
                line = "\033[33m#\033[0m"
                for j in range(frame_w):
                    if PAD <= i < PAD+inner_h and PAD <= j < PAD+inner_w:
                        si = i - PAD
                        sj = j - PAD
                        num = (si * sj) % 2
                        line += str(num) + " "
                    else:
                        line += "  "
                line += "\033[33m#\033[0m"
                print(line)
            print("\033[33m" + "#" * (frame_w*2 + 2) + "\033[0m")
        else:
            for i in range(rows):
                row = ""
                for j in range(cols):
                    num = (i * j) % 2
                    if style == "2":
                        row += "\033[33m" + str(num) + "\033[0m "
                    else:
                        row += str(num) + " "
                print(row)

    # ===== TRIANGLE =====
    if choice == "4" or choice == "5":
        print("{:>57}".format("\033[1;4mTRIANGLE\033[0m"))
        height = 10
        width_cells = height * 2 - 1
        if style == "3":
            inner_w = width_cells
            inner_h = height
            frame_w = inner_w + 2*PAD
            frame_h = inner_h + 2*PAD

            print("\033[32m" + "#" * (frame_w*2 + 2) + "\033[0m")
            for I in range(frame_h):
                line = "\033[32m#\033[0m"
                for J in range(frame_w):
                    ii = I - PAD
                    jj = J - PAD
                    if 0 <= ii < inner_h and 0 <= jj < inner_w:
                        left = inner_w//2 - ii
                        right = inner_w//2 + ii
                        if left <= jj <= right:
                            val = (ii + jj) % 2
                            line += str(val) + " "
                        else:
                            line += "  "
                    else:
                        line += "  "
                line += "\033[32m#\033[0m"
                print(line)
            print("\033[32m" + "#" * (frame_w*2 + 2) + "\033[0m")
        else:
            for i in range(1, height + 1):
                total_cells = width_cells
                row_cells = 2*i - 1
                leading_cells = (total_cells - row_cells) // 2
                row = "  " * leading_cells
                for j in range(row_cells):
                    val = (i + (leading_cells + j)) % 2
                    if style == "2":
                        row += "\033[32m" + str(val) + "\033[0m "
                    else:
                        row += str(val) + " "
                print(row)
    print()
    print()