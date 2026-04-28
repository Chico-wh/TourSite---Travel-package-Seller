
# 🧳 TourSITE – App de Venda de Pacotes de Viagem

[![Status do Projeto: Em Desenvolvimento Ativo](https://img.shields.io/badge/Status-Em%20Andamento-yellow.svg)]()

**TourSITE** é uma aplicação web construída com Django que permite que agências de viagem vendam pacotes turísticos online. Inclui funcionalidades essenciais como geração de vouchers, notificações por e-mail e integração com Stripe para pagamentos seguros.

Este projeto está atualmente em **desenvolvimento ativo**. Novas funcionalidades estão sendo adicionadas e melhorias são feitas constantemente.

---

## ✨ Funcionalidades

*   **Gerenciamento de Pacotes**: Crie, edite e exiba pacotes de viagem oferecidos pelas agências.
*   **Geração de Voucher**: Gere automaticamente vouchers digitais para o cliente após a compra.
*   **Notificações por E-mail**: Envie confirmações de compra, vouchers e atualizações diretamente para o e-mail do cliente.
*   **Integração com Stripe**: Pagamentos seguros com cartões de crédito/débito via Stripe.
*   **Painel Administrativo**: Área exclusiva para agências gerenciarem pacotes, vendas e relatórios.
*   **Sistema de Avaliação e Comentários**: Permite que clientes deixem feedback sobre os pacotes adquiridos.
*   **Design Responsivo**: Funciona perfeitamente em desktops, tablets e dispositivos móveis.

---

## 🛠️ Tecnologias Utilizadas

*   **Backend**: Python, Django
*   **Frontend**: HTML5, CSS3 (Design Responsivo)
*   **Banco de Dados**: SQLite (desenvolvimento) / PostgreSQL (recomendado para produção)
*   **Gateway de Pagamento**: Stripe
*   **Outras Integrações**: E-mail (SMTP)

---

## 🚀 Instalação e Configuração

Para executar este projeto localmente, siga os passos abaixo:

1.  **Clone este repositório:**
    ```bash
    git clone https://github.com/Chico-wh/TOURSITE---Django-simple-package-seller-app.git
    cd TOURSITE---Django-simple-package-seller-app
    ```

2.  **Crie um ambiente virtual:**
    ```bash
    # Windows
    python -m venv venv
    .\venv\Scripts\activate

    # macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Aplique as migrações do banco de dados:**
    ```bash
    python manage.py migrate
    ```

5.  **Crie um superusuário (admin):**
    ```bash
    python manage.py createsuperuser
    ```

6.  **Execute o servidor de desenvolvimento:**
    ```bash
    python manage.py runserver
    ```
    A aplicação estará disponível em [http://localhost:8000](http://localhost:8000).

---

## 📖 Como Usar

### Para Clientes
1.  Navegue pelos pacotes de viagem disponíveis.
2.  Use os filtros para pesquisar por categoria, local ou preço.
3.  Selecione um pacote e siga para o checkout seguro com Stripe.
4.  Após o pagamento, você receberá um e-mail de confirmação com seu voucher digital.

### Para Agências (via Painel Admin)
1.  Acesse o painel administrativo em [http://localhost:8000/admin](http://localhost:8000/admin).
2.  Faça login com suas credenciais de superusuário.
3.  Adicione novos pacotes de viagem com informações detalhadas, incluindo preços, imagens e descrições.
4.  Gerencie pacotes existentes, acompanhe vendas e visualize relatórios.

---

## 📅 Status do Projeto & Próximos Passos

**Este projeto está atualmente em andamento.**

Planos futuros incluem:

-   **Sistema de Recomendação**: Sugerir pacotes com base no histórico de navegação e compras do cliente.
-   **Mais Métodos de Pagamento**: Integrar PayPal e Pix.
-   **Painel da Agência**: Uma área dedicada para as agências gerenciarem seus próprios pacotes, vendas e relatórios de desempenho.
-   **Avaliação de Agências**: Permitir que clientes avaliem as agências.
-   **Suporte a Múltiplos Idiomas e Moedas**: Para alcance internacional.
-   **Integração com Redes Sociais**: Facilitar a promoção dos pacotes em plataformas sociais.

---

## 🤝 Contribuindo

Contribuições são muito bem-vindas! Se você tiver ideias para novas funcionalidades, encontrar algum bug ou quiser melhorar o código, fique à vontade para:

1.  Fazer um fork do projeto.
2.  Criar uma nova branch (`git checkout -b feature/NovaFuncionalidade`).
3.  Fazer commit das suas alterações (`git commit -m 'Adiciona nova funcionalidade'`).
4.  Enviar para a branch (`git push origin feature/NovaFuncionalidade`).
5.  Abrir um **Pull Request**.

---

## 📄 Licença

Este projeto é open-source e está disponível sob a **Licença MIT**.

---

## 📧 Contato

Felipe

-   GitHub: [Chico-wh](https://github.com/Chico-wh)
-   Link do Projeto: [https://github.com/Chico-wh/TOURSITE---Django-simple-package-seller-app](https://github.com/Chico-wh/TOURSITE---Django-simple-package-seller-app)

*Boas vendas!* 🎉
```
