def adicionar_contato(contatos):
  nome = input("Digite o nome do contato: ")
  tel = input("Digite o telefone do contato: ")
  email = input("Digite o email do contato: ")
  contatos.append({"nome": nome, "telefone": tel, "email": email, "favorito": False})

def listar_contatos(contatos):
  for i, contato in enumerate(contatos):
    print(f"\n{i + 1}. Nome: {contato['nome']}, Telefone: {contato['telefone']}, Email: {contato['email']}")

def editar_contato(contatos):
  listar_contatos(contatos)
  try:
    indice = int(input("Digite o número do contato que deseja editar: ")) - 1
    if indice < 0 or indice >= len(contatos):
      print("\nContato inválido.")
      return
    nome = input("\nDigite o novo nome do contato (deixe em branco para manter o atual): ")
    tel = input("\nDigite o novo telefone do contato (deixe em branco para manter o atual): ")
    email = input("\nDigite o novo email do contato (deixe em branco para manter o atual): ")
    if nome:
      contatos[indice]['nome'] = nome
    if tel:
      contatos[indice]['telefone'] = tel
    if email:
      contatos[indice]['email'] = email
  except ValueError:
    print("\nEntrada inválida.")        

def marcar_favorito(contatos, indice):
  contatos[indice]['favorito'] = not contatos[indice]['favorito']
  if contatos[indice]['favorito'] :
    status = "favorito"
    contatos[indice]["favorito"] = True 
  else:
    "não favorito"
    contatos[indice]["favorito"] = False
  print(f"\nContato '{contatos[indice]['nome']}' marcado como {status}.")

def listar_contatos_favoritos(contatos):
  favoritos = [c for c in contatos if c['favorito']]
  if not favoritos:
    print("\nNenhum contato favorito.")
    return
  for i, contato in enumerate(favoritos):
    print(f"\n{i + 1}. Nome: {contato['nome']}, Telefone: {contato['telefone']}, Email: {contato['email']}")

def apagar_contato(contatos, indice):
  nome = contatos[indice]['nome']
  del contatos[indice]
  print(f"\nContato '{nome}' apagado.")

contatos = []
while True:
  print("\nAgenda de Contatos")
  print("1. Adicionar contato")
  print("2. Listar contatos")
  print("3. editar contato")
  print("4. marcar/desmarcar contato como favorito")
  print("5. listar contatos favoritos")
  print("6. apagar contato")
  print("7. Sair")
  try:
    escolha = int(input("\nDigite uma opção: "))
  except ValueError:
    print("\nOpção inválida. Tente novamente.")
    continue
  else:
    if escolha == 1:
      adicionar_contato(contatos)
    elif escolha == 2:
      listar_contatos(contatos)
    elif escolha == 3:
      editar_contato(contatos)
    elif escolha == 4:
      listar_contatos(contatos)
      try:
        indice = int(input("\nDigite o número do contato que deseja marcar/desmarcar como favorito: ")) - 1
        if indice < 0 or indice >= len(contatos):
          print("\nContato inválido.")
          continue
        marcar_favorito(contatos, indice)
      except ValueError:
        print("Entrada inválida.")
        continue
    elif escolha == 5:
      listar_contatos_favoritos(contatos)
    elif escolha == 6:
      listar_contatos(contatos)
      try:
        indice = int(input("\nDigite o número do contato que deseja apagar: ")) - 1
        if indice < 0 or indice >= len(contatos):
          print("\nContato inválido.")
          continue
        apagar_contato(contatos, indice)
      except ValueError:
        print("\nEntrada inválida.")
        continue
    elif escolha == 7:
      print("\nSaindo da agenda de contatos. Até logo!")
      break