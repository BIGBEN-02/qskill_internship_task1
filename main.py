import pandas as pd
from pandas.core.methods.selectn import DataFrame
import matplotlib.pyplot as plt

#loaddata
data = pd.read_csv("student_performance.csv")




#basic information's
def dataset_info(data):
        print("\nstudent_performance")
        print(data.info())

# Display first rows
def preview_data(data, rows=5):
    print("\nPreview")
    print(data.head(rows))

preview_data(data,rows=17)

#average of any column
def mean_calculator(data,columns):
        return print( data[columns].mean())



#max value
def max_calculator(data,columns):
        return print(data[columns].max())


#min value
def min_calculator(data,columns):
        return print(data[columns].min())

#Bar Chart
def bar_chart(data, x_column,y_column):
    plt.figure(figsize=(8,5))
    plt.bar(data[x_column],data[y_column])
    plt.title(f"{y_column} vs {x_column}")
    plt.xlabel(x_column)
    plt.ylabel(y_column)
    plt.show()



#Scatter plot
def scatter_plot(data,x_column,y_column):
    plt.figure(figsize=(8,5))
    plt.title(f"{y_column} vs {x_column}")
    x = data[x_column]
    y = data[y_column]
    plt.scatter(x,y)

    plt.xlabel(x_column)
    plt.ylabel(y_column)
    plt.show()

#scatter_plot(data,"Attendance","Assignments")

def heat_map(data):
    corr = data.corr(numeric_only=True)
    plt.figure(figsize=(8,6))
    plt.imshow(corr,cmap="coolwarm")
    plt.colorbar()

    plt.xticks(range(len(corr.columns)),corr.columns, rotation = 45)
    plt.yticks(range(len(corr.columns)), corr.columns)
    plt.tight_layout()
    plt.show()


def main ():
    prompt = input("what do you want to calculate?,mean,max,min,heatmap,scatter plot")

    value = input("what column value do you want")


    try:
        if prompt == "mean":
            mean_calculator(data,value),
        elif prompt =="max":
            max_calculator(data,value),
        elif prompt == "min":
            min_calculator(data, value)
        elif prompt == "scatter plot":
            value2 = input("what do you want to plot the graph against")
            scatter_plot(data,value,value2)
        elif prompt== "heatmap":
            heat_map(data)
        else:
            print("Invalid option.")
    except ValueError:
        print("please retry or enter valid option")


main()

