# Sistema de Gestão de Benefícios - FACOM/UFU (SGB)

> **Este repositório contém o código-fonte do Sistema de Gestão de Benefícios desenvolvido como projeto prático de desenvolvimento de software.**
>
> **O desenvolvimento do sistema foi realizado como atividade prática de implementação, testes e manutenção do software, caracterizando atividade profissional na área de desenvolvimento de sistemas.**
>
> **O Trabalho de Conclusão de Curso relacionado ao projeto consistiu na documentação acadêmica do sistema, incluindo fundamentação teórica, metodologia, modelagem conceitual e elaboração da monografia.**
>
> **Dessa forma, as atividades práticas de desenvolvimento do sistema e as atividades acadêmicas do Trabalho de Conclusão de Curso foram realizadas de forma distinta e sem sobreposição de carga horária.**

O SGB é um sistema web desenvolvido para centralizar, gerenciar e dar transparência aos registros de concessões de benefícios (como diárias, passagens e inscrições em eventos) oferecidos a servidores e alunos da Faculdade de Computação (FACOM/UFU).

O sistema possui duas frentes principais:
1. Uma **Área Pública** de consulta, permitindo que qualquer pessoa filtre, pagine, visualize e exporte os dados consolidados.
2. Uma **Área Administrativa** restrita para gestão completa (CRUD) de todos os dados de apoio e concessões.

---

## ✨ Principais Funcionalidades

O sistema foi modelado com base em um levantamento de requisitos definindo dois atores principais: o **Público Geral** (externo) e o **Administrador/Técnico** (interno).

### Funcionalidades Públicas (`/concessoes/`)
* **Consulta Pública Paginada:** página aberta para visualização das concessões ordenadas da mais recente para a mais antiga (10 registros por página).
* **Filtragem Avançada:** permite filtrar os dados por:
  * Período (Data de Início e Data de Fim)
  * Tipo de Benefício
  * Centro de Custo
  * Fonte de Recurso
  * Nome do Beneficiário
* **Exportação de Dados:** exportação dos registros filtrados para arquivo `.csv` (compatível com Excel, usando delimitador `;` e UTF-8 com BOM).
* **Interface Responsiva:** layout construído com Bootstrap 5 e Bootstrap Icons.

### Funcionalidades Administrativas (`/sistema/`)
* **Login Seguro:** autenticação de usuários para acesso à área de gerenciamento.
* **Dashboard Personalizado:** interface de administração customizada com **Django Jazzmin** (tema `simplex`) e ajustes visuais próprios.
* **Gestão de Concessões (CRUD):** criação, leitura, atualização e exclusão de concessões, com validação de valor mínimo positivo e exportação de seleções para CSV.
* **Gestão de Dados de Apoio (CRUD):** controle completo das tabelas de apoio:
  * Beneficiários (`Beneficiary`)
  * Tipos de Benefício (`Benefit`)
  * Centros de Custo (`CostCenter`)
  * Fontes de Recurso (`Source`)
* **Gerenciamento de Usuários:** administração de usuários e grupos de permissão.

---

## 🛠️ Tecnologias Utilizadas

* **Backend:**
  * **Python**
  * **Django** — framework web principal e ORM
  * **django-environ** — carregamento de variáveis de ambiente via `.env`
* **Frontend:**
  * **HTML5 / CSS3** (com estilos personalizados em `benefits/static/`)
  * **Bootstrap 5 & Bootstrap Icons** — layout responsivo da área pública
  * **Django Templates (DTL)** — renderização dinâmica das páginas
* **Banco de Dados:**
  * **SQLite 3** — banco de dados padrão configurado para desenvolvimento
* **Admin & Tema:**
  * **Django Admin**
  * **Django Jazzmin** — tema moderno baseado em AdminLTE 3 / Bootstrap 4

---

## 🚀 Como Executar o Projeto

Siga os passos abaixo para rodar o projeto localmente:

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/thaisdam/gestao-beneficios-facom.git
   cd gestao-beneficios-facom
   ```

2. **Crie e ative um ambiente virtual:**
   ```powershell
   # Windows (PowerShell)
   python -m venv .venv

   # Caso a execução de scripts esteja bloqueada nesta sessão:
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

   .\.venv\Scripts\activate
   ```
   ```bash
   # macOS / Linux
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   pip install django-jazzmin
   ```
   *(Obs.: garanta que o pacote `django-jazzmin` esteja instalado no ambiente virtual, pois é utilizado no `INSTALLED_APPS`.)*

4. **Configure as variáveis de ambiente:**
   Crie um arquivo `.env` na raiz do projeto (junto ao `manage.py`) com o conteúdo abaixo:
   ```env
   DEBUG=True
   SECRET_KEY=coloque-aqui-uma-chave-secreta-segura
   DATABASE_URL=sqlite:///db.sqlite3
   ```

5. **Aplique as migrações do banco de dados:**
   ```bash
   python manage.py migrate
   ```

6. **Crie um superusuário** (para acessar a área administrativa):
   ```bash
   python manage.py createsuperuser
   ```

7. **Execute os testes automatizados (opcional):**
   ```bash
   python manage.py test
   ```

8. **Execute o servidor de desenvolvimento:**
   ```bash
   python manage.py runserver
   ```

9. **Acesse o sistema:**
   * **Página Pública:** `http://127.0.0.1:8000/concessoes/`
   * **Área Administrativa:** `http://127.0.0.1:8000/sistema/`

---

## 👤 Autor

**Thais Damasceno Silva**
* **GitHub:** [thaisdam](https://github.com/thaisdam)
* **LinkedIn:** [https://www.linkedin.com/in/thaisdam/](https://www.linkedin.com/in/thaisdam/)
