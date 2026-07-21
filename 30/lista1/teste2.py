x1, y1 = map(float, input().split())
x2, y2 = map(float, input().split()) 
distance = format(((x2-x1)**2 + (y2-y1)**2)**(1/2), '.4f')
print(distance)
##importante salvar, pois map e split divide aparentemente por espaço, tendo só que definir o tipo de variável antes