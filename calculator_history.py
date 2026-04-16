HISTORY_FILE="history.text"

def show_history():
    file=open(HISTORY_FILE,'r')
    lines=file.readlines()
    if len(lines) ==0:
        print("NO history found!")
    else:
        for line in reversed(lines):
            print(line.strip())
        file.close        
def clear_history():
    file=open(HISTORY_FILE,'w')
    file.close()
    print('history clear')

def save_to_history(equation,result):
    file=open(HISTORY_FILE,'a')
    file.write(equation+'='+str(result)+"\n")
    file.close()

def calculate(user_input):
    part=user_input.split()
    if len(part)!=3:
        print('Invlaid input.use format:numbder operator number(e.g 8+9)')
        return

    num1=float(part[0])
    op=part[1]
    num2=float(part[3])

    if op=="+":
        result=num1+num2
    elif op=="-":
        result=num1-num2
    elif op=="*":
        result=num1*num2
    elif op=="/":
        if num2==0:
            print('cannot divide by zero')
            return
        result=num1/num2
    else:
        print('Invalid operator.User ONLY + - * /')

    if int(result)==result:
        result=int(result)
    print("result:",result)
    save_to_history(user_input,result)

    def main():
        print('---SIMPLE CALCULATOR( type history,clear,or exit)')
        while True:
            user_input=input("Enter Calculation(+,-,*,/) or command (history clear,exit)")
            if user_input == 'exit':
                print('good bye')
                break
            elif user_input== 'history':
                show_history()
            elif user_input=='clear':
                clear_history()
            else:
                calculate(user_input)    


                               
    
