import unicodedata

# Discente: Luan Alves Lelis Costa
# Matricula: 202310352

#-------------------------------------------------------
# Recebe uma string e computa seus ngramas
#-------------------------------------------------------
def computa_ngrama(texto:str, n:int) -> set:
    ngrama = set()
    
    # Iteracao sobre a string para gerar os n-gramas
    # N-gramas de tamanho variavel de n ate 1
    for i in range(len(texto)):
        tamanho_max = min(n, len(texto) - i)
        for j in range(1, tamanho_max + 1):
            ngrama.add(texto[i:i+j])

    # Retorne a lista de n-gramas processados
    return ngrama

#-------------------------------------------------------
# Recebe duas listas de ngramas e calcula o  
# coeficiente de Jaccard entre eles
#--------------------------------------------------------
def jaccard(ngrama1:list, ngrama2:list):
    
    # Previne divisao por zero se ambos os textos forem vazios/invalidos
    if not ngrama1 and not ngrama2:
        return 0.0

    intersecao = len(ngrama1 & ngrama2) # Intersecao
    uniao = len(ngrama1 | ngrama2)      # Uniao
    
    return intersecao / uniao

#-------------------------------------------------------
# Retira os ruidos presentes no texto
#-------------------------------------------------------
def remover_ruido(texto:str):
    # Deixa todo o texto em maiusculo
    texto_corrigido = texto.upper()
    # Retira os pontos e as virgulas do texto
    texto_corrigido = texto_corrigido.replace(".", "").replace(",", "")
    # Transforma o texto em sua forma normalizada e separa os acentos da letra
    texto_corrigido = unicodedata.normalize('NFKD', texto_corrigido)
    # Filtra apenas os caracteres que nao sao marcas de combinacao
    texto_corrigido = "".join([c for c in texto_corrigido if not unicodedata.combining(c)])
    return texto_corrigido.strip()

def main():
    
    # Arquivo com lista de endereços
    lista_de_endereco = [endereco.strip() for endereco in open("enderecos.list")]
    
    # Tamanho do n grama
    n = 3
    # Base de dados 
    db = []

    # Pre-computa e armazena os SETS de n-gramas no banco de dados
    for endereco in lista_de_endereco:
        endereco_limpo = remover_ruido(endereco)
        db.append((endereco, computa_ngrama(endereco_limpo, n)))

    endereco_input = ""
    while True:
        endereco_input = input("Digite um endereço... (ou digite -1 para encerrar) \n")

        if endereco_input == "-1":
            break

        endereco_formalizado = remover_ruido(endereco_input)

        endereco_input_ngrama = computa_ngrama(endereco_formalizado, n)

        resultado = "Nenhum resultado encontrado."
        valAnterior = 0.0
        
        for enderecoOriginal, ngramasDB in db:
            valorJaccard = jaccard(endereco_input_ngrama, ngramasDB)
            
            # Usando > garante que manteremos o primeiro match em caso de empates
            if valorJaccard > valAnterior:
                valAnterior = valorJaccard
                resultado = enderecoOriginal

        # Exibe o resultado e o score para você debugar melhor a precisão
        print(f"Resultado: {resultado}\n")
    
    print("Busca encerrada!")

if __name__ == "__main__":
    main()
    
