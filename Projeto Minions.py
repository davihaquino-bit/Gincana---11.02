print("=" * 15 + "Entrevista de Emprego Minion" + "=" * 15)

nome = ""
while nome != "Banana":
    nome = input("Qual seu nome de Minion? ").capitalize()
    
    if nome == "Banana":
        break
    
    perguntas = [
        "Você se considera um minião ou minionzinho? ",
        "Você é um minion roxo ou um amarelo? ",
        "Como você descreveria sua personalidade como minion? "
    ]
    
    respostas = []
    
    for pergunta in perguntas:
        respostas.append(input(pergunta).capitalize())
    
    
    altura, cor, humor = respostas
    
    print("Estamos vendo se você é um candidato apto para roubar a lua conosco...")
    
    if cor == "Amarelo" and altura == "Minionzinho":
        print("Minion aprovado!")
        print("Setor designado: Setor de bananas")
        
    elif humor == "Malvado" or humor == "Rabugento":
        print("Candidato aprovado") 
        print("Cargo designado: Vilão junior")
        
    elif cor == "Roxo":
        print("Candidato aprovado.")
        print("Vilão junior responsável por auxiliar na dominação mundial")

print("Senha secreta detectada, bem vindo Bob. Entrevistas encerradas.")