import unicodedata

#-------------------------------------------------------
# Recebe uma string e computa seus ngramas
#-------------------------------------------------------
def computa_ngrama(texto:str, n:int):
    
    ngrama = []

    # Iteracao sobre a string para gerar os n-gramas
    # N-gramas de tamanho variavel de n ate 1
    for i in range(len(texto)-n):
        for j in range(1,n+1):
            ngrama.append(texto[i:i+j])

    # Retorne a lista de n-gramas processados
    return ngrama

#-------------------------------------------------------
# Recebe duas listas de ngramas e calcula o  
# coeficiente de Jaccard entre eles
#--------------------------------------------------------
def jaccard(ngrama1:list, ngrama2:list):
    
    ngrama1 = set(ngrama1)
    ngrama2 = set(ngrama2)

    uniao = ngrama1 | ngrama2
    intersecao = ngrama1.intersection(ngrama2)

    tamUniao = len(uniao)
    tamIntersecao = len(intersecao)
    
    resultado = tamIntersecao/tamUniao 
    return resultado

#-------------------------------------------------------
# Calcula a similaridade entre duas strings usando o jaccard
#-------------------------------------------------------
def computa_similaridade(ngrama1:list, ngrama2:list):

    return jaccard(ngrama1, ngrama2)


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

    return texto_corrigido

def main():
    
    # Arquivo com lista de endereços
    lista_de_endereco = [endereco.strip() for endereco in open("enderecos.list")]
    
    # Tamanho do n grama
    n = 3
    # Base de dados 
    db = []
    for endereco in lista_de_endereco:
        endereco = remover_ruido(endereco)
        db.append((endereco, computa_ngrama(endereco, n)))

    endereco_input = ""
    while (endereco_input != "-1"):
        # Receba o input do usuário
        endereco_input = input("Digite um endereço... (ou digite -1 para encerrar) \n")

        endereco_formalizado = remover_ruido(endereco_input)

        endereco_input_ngrama = computa_ngrama(endereco_formalizado, n)

        resultado = "???"
        valAnterior = 0
        
        for endereco in db:
            valorJaccard = computa_similaridade(endereco_input_ngrama, endereco[1])
            if (valorJaccard >= valAnterior):
                valAnterior = valorJaccard
                resultado = endereco[0]

        if endereco_input!="-1":
            print(resultado)
    
    print("Busca encerrada!")

if __name__ == "__main__":
    main()
    
