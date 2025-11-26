# 📊 Calculadora de Serviços Freelance - Programador

Uma ferramenta completa em **Python** para calcular custos, analisar cronogramas e visualizar dados de projetos freelance de desenvolvimento.

## 🎯 Funcionalidades

### Análise Financeira e Visualizações
* **Cálculo de Receita:** Valor bruto (baseado em horas e taxa horária), impostos, custos operacionais proporcionais (contabilidade e insumos) e lucro líquido.
* **Margem de Lucro:** Cálculo da margem sobre o valor bruto.
* **Visualização (Matplotlib):** Geração de gráficos para comparar valor **Bruto vs. Líquido** e um **Dashboard** completo com um resumo financeiro e de cronograma.

### Análise de Cronograma
* **Previsão de Entrega:** Cálculo de dias de trabalho necessários e previsão de data de entrega.
* **Flexibilidade de Agenda:** Consideração de finais de semana e feriados nacionais (2025).
* **Validação de Carga Horária:** Alertas automáticos sobre expectativas de entrega e risco de *burnout* (carga horária > 8h/dia).
* **Visualização (Matplotlib):** Geração de um **Gráfico de Timeline** para visualizar dias corridos vs. dias de trabalho e a **Distribuição de Horas** ao longo do projeto.

---

## 📋 Requisitos

* Python 3.8 ou superior
* Bibliotecas listadas em `requirements.txt`

## 🚀 Instalação

1. Clone ou baixe este projeto
2. Instale as dependências:

```bash
pip install -r requirements.txt
```

## 💻 Como Usar

Execute o programa principal:

```bash
python main.py
```

O programa irá solicitar as seguintes informações:

### Dados Financeiros
- **Valor por hora (R$)**: Sua taxa horária
- **Total de horas do projeto**: Estimativa de horas necessárias
- **Porcentagem de imposto (%)**: Percentual de impostos a pagar
- **Valor mensal de contabilidade (R$)**: Custo mensal com contador
- **Custo de insumos (R$)**: Custos mensais com internet, luz, etc.

### Dados de Cronograma
- **Horas por dia de trabalho**: Quantas horas você trabalhará por dia
- **Trabalha nos finais de semana?**: Sim ou não
- **Trabalha em feriados?**: Sim ou não
- **Data de início**: Data de início do projeto (formato: DD/MM/AAAA)

## 📊 Exemplo de Uso

```
💰 Valor por hora (R$): 100
⏱️  Total de horas do projeto: 160
📊 Porcentagem de imposto (%): 15
📝 Valor mensal de contabilidade (R$): 200
🔌 Custo de insumos - internet, luz, etc (R$): 150

⏰ Horas por dia de trabalho: 8
📅 Trabalha nos finais de semana? (s/n): n
🎉 Trabalha em feriados? (s/n): n
📆 Data de início (DD/MM/AAAA): 01/12/2025
```

### Resultado
O programa irá:
1. Calcular todos os valores financeiros
2. Determinar a data de entrega prevista
3. Validar se a carga horária é razoável
4. Exibir um resumo completo no terminal
5. Gerar visualizações gráficas (se solicitado)


## ⚠️ Alertas de Carga Horária

O sistema fornece alertas sobre a carga horária:
- ✅ **Até 8h/dia**: Carga horária dentro do esperado
- ⚠️ **8-12h/dia**: Carga horária acima do recomendado
- ⚠️ **Acima de 12h/dia**: Carga horária muito alta - risco de burnout

## 🗓️ Feriados Considerados

O sistema considera os seguintes feriados nacionais brasileiros (2025):
- 01/01 - Ano Novo
- 18/04 - Sexta-feira Santa
- 21/04 - Tiradentes
- 01/05 - Dia do Trabalho
- 07/09 - Independência
- 12/10 - Nossa Senhora Aparecida
- 02/11 - Finados
- 15/11 - Proclamação da República
- 25/12 - Natal

## 📝 Notas

- Os custos de contabilidade e insumos são calculados proporcionalmente ao tempo do projeto
- A margem de lucro é calculada sobre o valor bruto
- O sistema valida todas as entradas para evitar erros
- As visualizações são geradas usando matplotlib com estilo profissional

## 🤝 Contribuições

Sinta-se à vontade para sugerir melhorias ou reportar problemas!

## 📄 Licença

Este projeto é de uso livre para fins educacionais e profissionais.
