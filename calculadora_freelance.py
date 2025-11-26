from datetime import datetime, timedelta
from typing import Dict, Tuple


class CalculadoraFreelance:
    """Classe para calcular custos e analisar cronograma de projetos freelance"""
    
    def __init__(self):
        self.dados_projeto = {}
        self.resultados = {}
    
    def coletar_dados_financeiros(self) -> Dict:
        print("\n" + "="*60)
        print("CALCULADORA DE SERVIÇOS FREELANCE - DADOS FINANCEIROS")
        print("="*60 + "\n")
        
        while True:
            try:
                valor_hora = float(input("💰 Valor por hora (R$): ").replace(",", "."))
                if valor_hora <= 0:
                    print("❌ O valor deve ser maior que zero!")
                    continue
                break
            except ValueError:
                print("❌ Por favor, insira um número válido!")
        
        while True:
            try:
                horas_projeto = float(input("⏱️  Total de horas do projeto: ").replace(",", "."))
                if horas_projeto <= 0:
                    print("❌ O número de horas deve ser maior que zero!")
                    continue
                break
            except ValueError:
                print("❌ Por favor, insira um número válido!")
        
        while True:
            try:
                porcentagem_imposto = float(input("📊 Porcentagem de imposto (%): ").replace(",", "."))
                if porcentagem_imposto < 0 or porcentagem_imposto > 100:
                    print("❌ A porcentagem deve estar entre 0 e 100!")
                    continue
                break
            except ValueError:
                print("❌ Por favor, insira um número válido!")
        
        while True:
            try:
                valor_contabilidade = float(input("📝 Valor mensal de contabilidade (R$): ").replace(",", "."))
                if valor_contabilidade < 0:
                    print("❌ O valor não pode ser negativo!")
                    continue
                break
            except ValueError:
                print("❌ Por favor, insira um número válido!")
        
        while True:
            try:
                custo_insumos = float(input("🔌 Custo de insumos - internet, luz, etc (R$): ").replace(",", "."))
                if custo_insumos < 0:
                    print("❌ O valor não pode ser negativo!")
                    continue
                break
            except ValueError:
                print("❌ Por favor, insira um número válido!")
        
        self.dados_projeto.update({
            'valor_hora': valor_hora,
            'horas_projeto': horas_projeto,
            'porcentagem_imposto': porcentagem_imposto,
            'valor_contabilidade': valor_contabilidade,
            'custo_insumos': custo_insumos
        })
        
        return self.dados_projeto
    
    def coletar_dados_cronograma(self) -> Dict:
        print("\n" + "="*60)
        print("DADOS DE CRONOGRAMA")
        print("="*60 + "\n")
        
        while True:
            try:
                horas_dia = float(input("⏰ Horas por dia de trabalho: ").replace(",", "."))
                if horas_dia <= 0 or horas_dia > 24:
                    print("❌ O número de horas deve estar entre 0 e 24!")
                    continue
                break
            except ValueError:
                print("❌ Por favor, insira um número válido!")
        
        while True:
            trabalha_fim_semana = input("📅 Trabalha nos finais de semana? (s/n): ").lower().strip()
            if trabalha_fim_semana in ['s', 'n', 'sim', 'não', 'nao']:
                trabalha_fim_semana = trabalha_fim_semana in ['s', 'sim']
                break
            print("❌ Por favor, responda 's' para sim ou 'n' para não!")
        
        while True:
            trabalha_feriados = input("🎉 Trabalha em feriados? (s/n): ").lower().strip()
            if trabalha_feriados in ['s', 'n', 'sim', 'não', 'nao']:
                trabalha_feriados = trabalha_feriados in ['s', 'sim']
                break
            print("❌ Por favor, responda 's' para sim ou 'n' para não!")
        
        while True:
            try:
                data_inicio_str = input("📆 Data de início (DD/MM/AAAA): ").strip()
                data_inicio = datetime.strptime(data_inicio_str, "%d/%m/%Y")
                break
            except ValueError:
                print("❌ Formato de data inválido! Use DD/MM/AAAA")
        
        self.dados_projeto.update({
            'horas_dia': horas_dia,
            'trabalha_fim_semana': trabalha_fim_semana,
            'trabalha_feriados': trabalha_feriados,
            'data_inicio': data_inicio
        })
        
        return self.dados_projeto
    
    def calcular_custos(self) -> Dict:
        valor_bruto = self.dados_projeto['valor_hora'] * self.dados_projeto['horas_projeto']
        valor_imposto = valor_bruto * (self.dados_projeto['porcentagem_imposto'] / 100)
        valor_liquido = valor_bruto - valor_imposto
        dias_projeto = self.calcular_dias_trabalho()
        meses_projeto = dias_projeto / 30
        
        custo_contabilidade_projeto = self.dados_projeto['valor_contabilidade'] * meses_projeto
        custo_insumos_projeto = self.dados_projeto['custo_insumos'] * meses_projeto
        custo_total = valor_imposto + custo_contabilidade_projeto + custo_insumos_projeto
        
        lucro_liquido = valor_bruto - custo_total
        margem_lucro = (lucro_liquido / valor_bruto * 100) if valor_bruto > 0 else 0
        
        self.resultados.update({
            'valor_bruto': valor_bruto,
            'valor_imposto': valor_imposto,
            'valor_liquido': valor_liquido,
            'custo_contabilidade': custo_contabilidade_projeto,
            'custo_insumos': custo_insumos_projeto,
            'custo_total': custo_total,
            'lucro_liquido': lucro_liquido,
            'margem_lucro': margem_lucro,
            'meses_projeto': meses_projeto
        })
        
        return self.resultados
    
    def calcular_dias_trabalho(self) -> int:
        horas_totais = self.dados_projeto['horas_projeto']
        horas_dia = self.dados_projeto['horas_dia']
        
        dias_necessarios = horas_totais / horas_dia
        return int(dias_necessarios) + (1 if dias_necessarios % 1 > 0 else 0)
    
    def calcular_data_entrega(self) -> Tuple[datetime, int]:
        data_atual = self.dados_projeto['data_inicio']
        dias_restantes = self.calcular_dias_trabalho()
        dias_corridos = 0
        
        feriados_2025 = [
            datetime(2025, 1, 1),
            datetime(2025, 4, 18),
            datetime(2025, 4, 21),
            datetime(2025, 5, 1),
            datetime(2025, 9, 7),
            datetime(2025, 10, 12),
            datetime(2025, 11, 2),
            datetime(2025, 11, 15),
            datetime(2025, 12, 25),
        ]
        
        while dias_restantes > 0:
            data_atual += timedelta(days=1)
            dias_corridos += 1
            
            if not self.dados_projeto['trabalha_fim_semana']:
                if data_atual.weekday() >= 5:
                    continue
            
            if not self.dados_projeto['trabalha_feriados']:
                if data_atual in feriados_2025:
                    continue
            
            dias_restantes -= 1
        
        return data_atual, dias_corridos
    
    def analisar_cronograma(self) -> Dict:
        dias_trabalho = self.calcular_dias_trabalho()
        data_entrega, dias_corridos = self.calcular_data_entrega()
        
        horas_totais = self.dados_projeto['horas_projeto']
        horas_dia = self.dados_projeto['horas_dia']
        
        expectativa_razoavel = horas_dia <= 8
        
        if horas_dia > 12:
            alerta = "⚠️ ATENÇÃO: Carga horária muito alta! Risco de burnout."
        elif horas_dia > 8:
            alerta = "⚠️ CUIDADO: Carga horária acima do recomendado."
        else:
            alerta = "✅ Carga horária dentro do esperado."
        
        self.resultados.update({
            'dias_trabalho': dias_trabalho,
            'dias_corridos': dias_corridos,
            'data_entrega': data_entrega,
            'expectativa_razoavel': expectativa_razoavel,
            'alerta_cronograma': alerta
        })
        
        return self.resultados
    
    def exibir_resumo(self):
        print("\n" + "╔" + "═"*58 + "╗")
        print(f"║{'RESUMO DO PROJETO FREELANCE':^58}║")
        print("╠" + "═"*58 + "╣")
        
        # Análise Financeira
        print(f"║{' 💰 ANÁLISE FINANCEIRA':<57}║")
        print(f"║{'─'*58}║")
        print(f"║  Valor Bruto:           R$ {self.resultados['valor_bruto']:>15,.2f}               ║")
        print(f"║  Impostos ({self.dados_projeto['porcentagem_imposto']:>4.1f}%):      R$ {self.resultados['valor_imposto']:>15,.2f}               ║")
        print(f"║  Contabilidade:         R$ {self.resultados['custo_contabilidade']:>15,.2f}               ║")
        print(f"║  Insumos:               R$ {self.resultados['custo_insumos']:>15,.2f}               ║")
        print(f"║{'─'*58}║")
        print(f"║  Custo Total:           R$ {self.resultados['custo_total']:>15,.2f}               ║")
        print(f"║  Lucro Líquido:         R$ {self.resultados['lucro_liquido']:>15,.2f}               ║")
        print(f"║  Margem de Lucro:          {self.resultados['margem_lucro']:>15.1f}%              ║")
        print(f"║{' '*58}║")
        
        # Análise de Cronograma
        print(f"║{' 📅 ANÁLISE DE CRONOGRAMA':<57}║")
        print(f"║{'─'*58}║")
        print(f"║  Data de Início:           {self.dados_projeto['data_inicio'].strftime('%d/%m/%Y'):>19}           ║")
        print(f"║  Data de Entrega:          {self.resultados['data_entrega'].strftime('%d/%m/%Y'):>19}           ║")
        print(f"║  Dias de Trabalho:         {self.resultados['dias_trabalho']:>19} dias      ║")
        print(f"║  Dias Corridos:            {self.resultados['dias_corridos']:>19} dias      ║")
        print(f"║  Horas por Dia:            {self.dados_projeto['horas_dia']:>19.1f}h          ║")
        print(f"║  Total de Horas:           {self.dados_projeto['horas_projeto']:>19.1f}h          ║")
        print(f"║{' '*58}║")
        
        alerta = self.resultados['alerta_cronograma']
        print(f"║{'STATUS DO CRONOGRAMA':^58}║")

        if "⚠️" in alerta:
            emoji = "⚠️ "
            texto = alerta.replace("⚠️ ", "")
        elif "✅" in alerta:
            emoji = "✅ "
            texto = alerta.replace("✅ ", "")
        else:
            emoji = ""
            texto = alerta
            
        largura_total = 56
        
        tamanho_texto = len(texto)
        espaco_emoji = 2 if emoji else 0
        
        padding_total = largura_total - tamanho_texto - espaco_emoji
        padding_esq = padding_total // 2
        padding_dir = padding_total - padding_esq
        
        linha_alerta = " " * padding_esq + emoji + texto + " " * padding_dir
        
        print(f"║ {linha_alerta}║")
        
        print("╚" + "═"*58 + "╝" + "\n")
