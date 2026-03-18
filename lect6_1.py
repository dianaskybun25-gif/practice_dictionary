def change_coords(x1, y1, x2, y2, dict):

    dict["coords"] = [[x1, y1], [x2, y2]] #при зверненні до елементу словника, назву не вказувати, тільки ключ у дужках
    dict["width"] = abs(x1-x2)
    dict["height"] = abs(y1-y2)
    return dict

#figures = [
    {"width" : 7, "height" : 6, "color" : "blue","coords" : [[0,6], [7,0]]},
    {"width" : 10, "height" : 5, "color" : "blue","coords" : [[0,5], [10,0]]}

#for figure in figures:
    #print(figure["coords"])


rectangle = {"width" : 7, "height" : 6, "color" : "blue","coords" : [[0,6], [7,0]]} #якщо передаємо словник в функцію, то він змінюється і поза нею

rectangle_2 = change_coords(1, 4, 6, 8, rectangle)
print(rectangle)
print(rectangle_2)