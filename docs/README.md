# 🗺️ Arquitetura: do código à requisição

O diagrama abaixo mostra como o código da API é transformado em uma imagem Docker, que é então executada em um container, e como uma requisição HTTP do usuário percorre esse caminho até a resposta voltar.

![Diagrama da containerização](./processo_container.png)

## 🎨 Legenda
| COR | O que representa |
|---|---|
| 🔴 | Usuário/Cliente | 
| 🔵 | API (container) | 
| 🟣 | Imagem Docker | 
| 🟡 | Os arquivos do projeto | 
| 🟢 | Arquivo que gerencia o container (docker-compose.yml) | 


## 🏗️ 1. Construção da imagem

Na build da imagem, o Docker pega os arquivos de configuração (Dockerfile, poetry.lock e pyproject.toml) e o código da API (app.py), e cria uma imagem que contém tudo que é necessário para rodar a aplicação.
O comando `docker-compose up --build` faz o build e dá à imagem o nome `projetoprincipal_app:lastet`: projetoprincipal é o nome da pasta do projeto, app é o serviço no docker-compose.yml e lastet é a tag padrão.
## ▶️ 2. Execução do container

O docker-compose.yml configura a porta (8000:8000), o arquivo de variáveis de ambiente(env_file) e os volumes do container. O nome do container é definido diretamente na linha `container_name:` e é diferente da imagem: A imagem é o pacote pronto, e o container é essa imagem em execução. 
O container é iniciado com o comando `docker-compose up -d`, que roda a aplicação em segundo plano.
Rodando o container, o Docker executa o comando `command: ["poetry", "run", "uvicorn","app:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]`

## 🌐 3. Caminho de uma requisição

O caminho de uma requisição HTTP do usuário até a resposta voltar é o seguinte:
Cliente envia uma requisição HTTP para a URL `http://localhost:8000/tarefas`, que é mapeada para a porta 8000 do container. O Docker redireciona a requisição para o container, que executa o código da API e retorna a resposta para o usuário.
A API usa autenticação HTTP Basic: o cliente envia usuário e senha no cabeçalho da requisição (no curl, com -u admin:admin). O app.py recebe esses dados como HTTPBasicCredentials e compara com os valores certos usando secrets.compare_digest. Se baterem, a requisição é processada. Se não, a API responde 401.

Exemplo de caminho de uma requisição:
```text
Usuário → HTTP GET /tarefas → localhost:8000 → (8000:8000) → container:8000 → uvicorn → resposta
```

## 🔐 Por que o .env não entra na imagem?

O arquivo `.env` não é incluído na imagem por questões de segurança, para que a senha não fique exposta. Ele é listado no `.dockerignore`, que impede que o Docker copie o arquivo para a imagem durante o build.
Caso o arquivo `.env` fosse incluído na imagem, a senha ficaria exposta e qualquer pessoa que tivesse acesso à imagem poderia descobrir a senha e acessar a API sem autorização. Por isso, é importante manter o arquivo `.env` fora da imagem e apenas no host, onde ele pode ser lido pelo container durante a execução.
O .env chega ao container pela linha env_file: .env do docker-compose.yml: o Compose lê o arquivo no host e transforma cada linha (USUARIO=admin, SENHA=admin...) em uma variável de ambiente do container. Lá dentro, o app.py lê essas variáveis com os.getenv("USUARIO") e os.getenv("SENHA") para autenticar as requisições.

## ▶️ Construir e subir
Para rodar a aplicação, siga as instruções do [README principal](../README.md#-rodando-com-docker).