
import math

def main():

    '''
    T_points=[0,0,0,1,1]
    f_info_array=[[1,2,-4],[2,3]]
    '''

    # getting the information

    while True:
        number_of_points=int(input("please enter the number of points: "))
        f_info_array=[]
        T_points=[]

        print("please enter the points with a space after each point: ")
        lst=input("points are: ").split()
        points_array=[float(i) for i in lst]

        print("enter the information of each point and their derivation information if they have any line by line starting from the first point: ")
        for i in range(number_of_points):
            lst=input(f"info of point X{i} : ").split()
            f_info_point_i=[float(i) for i in lst]
            info_size=len(f_info_point_i)

            # making the T points array
            for j in range(info_size):
                T_points.append(points_array[i])

            f_info_array.append(f_info_point_i)

        # showing the information
        print("the T_points are: " , T_points)
        print("the points' info : " , f_info_array)
        user_answer=input("Do you want to change some parts please answer with (Yes/No): ")

        if user_answer=="Yes":
            continue
        elif user_answer=="No":
            break

    alpha=float(input("please enter the point a you want to esstimate its f(a) : "))

    # newton function
    def Newton(array):
        size=len(array)
        k=size-1

        # base case 1: f[ti, tj]
        if size==2 and T_points[array[0]]!=T_points[array[1]]:
            xi=0
            xj=0

            for i in range(len(points_array)):
                if points_array[i]==T_points[array[0]]:
                    xi=i
                if points_array[i]==T_points[array[1]]:
                    xj=i

            answer=float(
                (f_info_array[xi][0] - f_info_array[xj][0]) /
                (T_points[array[0]] - T_points[array[1]])
            )
            return answer

        # base case 2: ti=ti+1=...=ti+k=x
        elif T_points[array[0]]==T_points[array[size-1]]:
            xi=0
            for i in range(len(points_array)):
                if points_array[i]==T_points[array[0]]:
                    xi=i
                    break

            answer=float(f_info_array[xi][k] / math.factorial(k))
            return answer

        else:
            return float(
                (Newton(array[:size-1]) - Newton(array[1:])) /
                (T_points[array[0]] - T_points[array[k]])
            )

    size_of_T_Points=len(T_points)

    def calculate_pn_f_values():
        pn_newtons_values=[]
        ti=[0]

        for i in range(size_of_T_Points-1):
            ti.append(i+1)
            pn_newtons_values.append(Newton(ti))

        return pn_newtons_values

    def Pn(alpha):

        s=''
        s+=f"{f_info_array[0][0]} "
        coeffecients=calculate_pn_f_values()
        x_ti=[]
        answer_x_ti=''

        alpha_ti_array=[]
        alpha_ti=1

        Value_of_alpha=f_info_array[0][0]

        for i in range(len(coeffecients)):
            answer_x_ti+=f"(x-{T_points[i]})"
            x_ti.append(answer_x_ti)

            alpha_ti=alpha_ti*(alpha-T_points[i])
            alpha_ti_array.append(alpha_ti)

        n=len(coeffecients)
        for i in range(n):
            s+=f"+ {coeffecients[i]}{x_ti[i]} "
            Value_of_alpha+=coeffecients[i]*alpha_ti_array[i]

        print("the Pn(x) = " , s)
        print(f"Pn({alpha}) is : {Value_of_alpha}")

    while True:
        Pn(alpha)
    
        user_answer = input(
            "Do you want to evaluate the polynomial at another point? (Yes/No): "
        )
    
        if user_answer == "No":
            break
        elif user_answer == "Yes":
            alpha = float(input(
                "Please enter another point to evaluate: "
            ))

main()
