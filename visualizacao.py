import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from datetime import datetime, timedelta
import numpy as np


class VisualizadorDados:
    """Classe para criar visualizações dos dados do projeto freelance"""
    
    def __init__(self, dados_projeto: dict, resultados: dict):
        self.dados = dados_projeto
        self.resultados = resultados
        
        plt.style.use('seaborn-v0_8-whitegrid')
        self.colors = {
            'primary': '#2c3e50',
            'secondary': '#34495e',
            'accent': '#3498db',
            'success': '#27ae60',
            'warning': '#f39c12',
            'danger': '#c0392b',
            'light': '#ecf0f1',
            'text': '#2c3e50'
        }
        
        plt.rcParams['figure.facecolor'] = '#f4f6f7'
        plt.rcParams['axes.facecolor'] = '#ffffff'
        plt.rcParams['font.size'] = 10
        plt.rcParams['font.family'] = 'sans-serif'
        plt.rcParams['text.color'] = self.colors['text']
        plt.rcParams['axes.labelcolor'] = self.colors['text']
        plt.rcParams['xtick.color'] = self.colors['text']
        plt.rcParams['ytick.color'] = self.colors['text']


    def criar_grafico_comparativo(self, ax):
        """Cria gráfico de barras comparando valores bruto vs líquido"""
        categorias = ['Valor\nBruto', 'Impostos', 'Custos\nOperacionais', 'Lucro\nLíquido']
        valores = [
            self.resultados['valor_bruto'],
            self.resultados['valor_imposto'],
            (self.resultados['custo_contabilidade'] + self.resultados['custo_insumos']),
            self.resultados['lucro_liquido']
        ]
        
        cores = [self.colors['success'], self.colors['danger'], self.colors['warning'], self.colors['accent']]
        
        bars = ax.bar(categorias, valores, color=cores, width=0.6, zorder=3)
        
        for bar, valor in zip(bars, valores):
            height = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2.,
                height + (max(valores)*0.02),
                f'R$ {valor:,.0f}',
                ha='center',
                va='bottom',
                fontweight='bold',
                fontsize=9,
                color=self.colors['text']
            )
        
        ax.grid(axis='y', linestyle='--', alpha=0.5, zorder=0)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.spines['left'].set_visible(False)
        
        ax.set_ylabel('Valor (R$)', fontweight='bold')
        ax.set_title('Composição Financeira', fontsize=12, fontweight='bold', pad=20, color=self.colors['primary'])
        
        ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'R$ {x:,.0f}'))


    def criar_grafico_timeline(self, ax):
        """Cria visualização do cronograma do projeto estilo Gantt simplificado"""
        data_inicio = self.dados['data_inicio']
        data_fim = self.resultados['data_entrega']
        dias_trabalho = self.resultados['dias_trabalho']
        dias_corridos = self.resultados['dias_corridos']
        
        ax.set_ylim(0, 3)
        ax.set_xlim(0, dias_corridos + (dias_corridos * 0.1))
        ax.axis('off')
        
        ax.text(0, 2.2, 'Duração Total do Projeto (Dias Corridos)', fontweight='bold', fontsize=10)
        rect_total = mpatches.FancyBboxPatch((0, 1.5), dias_corridos, 0.5, 
                                            boxstyle="round,pad=0.1", 
                                            ec="none", fc=self.colors['light'])
        ax.add_patch(rect_total)
        
        proporcao = dias_trabalho / dias_corridos if dias_corridos > 0 else 0
        width_trabalho = dias_corridos * proporcao
        
        rect_trabalho = mpatches.FancyBboxPatch((0, 1.5), width_trabalho, 0.5, 
                                               boxstyle="round,pad=0.1", 
                                               ec="none", fc=self.colors['accent'], alpha=0.8)
        ax.add_patch(rect_trabalho)
        
        ax.text(width_trabalho/2, 1.75, f"{dias_trabalho} dias úteis",
                ha='center', va='center', color='white', fontweight='bold')
        
        ax.text(dias_corridos, 1.75, f"{dias_corridos} dias totais", 
                ha='right', va='center', color=self.colors['text'], fontweight='bold', alpha=0.6)
        
        ax.text(0, 1.2, data_inicio.strftime("%d/%m"), ha='left', fontsize=9)
        ax.text(dias_corridos, 1.2, data_fim.strftime("%d/%m"), ha='right', fontsize=9)
        
        ax.set_title(
            f'Cronograma do Projeto',
            fontsize=12,
            fontweight='bold',
            pad=10,
            color=self.colors['primary']
        )

    
    def criar_grafico_horas(self, ax):
        """Cria gráfico mostrando distribuição de horas com datas reais"""
        horas_dia = self.dados['horas_dia']
        dias_trabalho = self.resultados['dias_trabalho']
        data_inicio = self.dados['data_inicio']
        trabalha_fim_semana = self.dados.get('trabalha_fim_semana', False)
        trabalha_feriados = self.dados.get('trabalha_feriados', False)
        
        datas_plot = []
        horas_plot = []
        data_atual = data_inicio
        dias_trabalho_restantes = dias_trabalho
        
        feriados_2025 = [
            datetime(2025, 1, 1), datetime(2025, 4, 18), datetime(2025, 4, 21),
            datetime(2025, 5, 1), datetime(2025, 9, 7), datetime(2025, 10, 12),
            datetime(2025, 11, 2), datetime(2025, 11, 15), datetime(2025, 12, 25),
        ]
        
        while dias_trabalho_restantes > 0:
            eh_dia_util = True
            
            if not trabalha_fim_semana and data_atual.weekday() >= 5:
                eh_dia_util = False
            
            if not trabalha_feriados and data_atual in feriados_2025:
                eh_dia_util = False
            
            datas_plot.append(data_atual)
            
            if eh_dia_util:
                horas_plot.append(horas_dia)
                dias_trabalho_restantes -= 1
            else:
                horas_plot.append(0)
            
            data_atual += timedelta(days=1)
            
            if (data_atual - data_inicio).days > 365 * 2:
                break
        
        if len(datas_plot) > 60:
             datas_plot = datas_plot[:60]
             horas_plot = horas_plot[:60]

        x_labels = [d.strftime("%d/%m") for d in datas_plot]
        x_pos = range(len(datas_plot))
        y = horas_plot
        
        ax.fill_between(x_pos, y, color=self.colors['accent'], alpha=0.3)
        ax.plot(x_pos, y, color=self.colors['accent'], linewidth=2, marker='o', markersize=4)
        
        ax.set_xticks(x_pos)
        ax.set_xticklabels(x_labels, rotation=45, ha='right')
        
        if len(datas_plot) > 10:
            for i, label in enumerate(ax.get_xticklabels()):
                if i % 2 != 0:  
                    label.set_visible(False)
        
        ax.axhline(y=8, color=self.colors['danger'], linestyle='--', linewidth=1.5, alpha=0.7, label='Limite Recomendado (8h)')
        
        ax.set_ylim(0, max(horas_dia + 2, 10))
        ax.set_xlabel('Datas de Trabalho', fontweight='bold')
        ax.set_ylabel('Horas/Dia', fontweight='bold')
        ax.set_title('Carga Horária Diária', fontsize=12, fontweight='bold', pad=20, color=self.colors['primary'])
        
        ax.grid(True, linestyle='--', alpha=0.5)
        ax.legend(loc='upper right', frameon=True)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
    
    def gerar_dashboard(self, salvar_arquivo: bool = True):
        fig = plt.figure(figsize=(16, 10))
        fig.suptitle(
            'DASHBOARD - ANÁLISE DE PROJETO FREELANCE',
            fontsize=18,
            fontweight='bold',
            color=self.colors['primary'],
            y=0.99
        )

        gs = fig.add_gridspec(3, 2, hspace=0.4, wspace=0.3, top=0.90, bottom=0.05, left=0.08, right=0.95)
        
        ax1 = fig.add_subplot(gs[0, 0])
        self.criar_grafico_comparativo(ax1)
        
        ax2 = fig.add_subplot(gs[0, 1])
        self.criar_grafico_timeline(ax2)
        
        ax3 = fig.add_subplot(gs[1, :])
        self.criar_grafico_horas(ax3)
        
        ax5 = fig.add_subplot(gs[2, :])
        ax5.axis('off')
        
        ax5.text(0.5, 0.9, "RESUMO GERAL DO PROJETO",
                ha='center', va='center', fontsize=14, fontweight='bold', color=self.colors['primary'],
                transform=ax5.transAxes)
        
        ax5.text(0.25, 0.7, "FINANCEIRO",
                ha='center', va='center', fontsize=11, fontweight='bold', color=self.colors['secondary'],
                transform=ax5.transAxes)
        
        texto_financeiro = (
            f"Valor Bruto:   R$ {self.resultados['valor_bruto']:,.2f}\n"
            f"Lucro Líquido: R$ {self.resultados['lucro_liquido']:,.2f}\n"
            f"Margem Lucro:  {self.resultados['margem_lucro']:.1f}%"
        )
        
        ax5.text(0.25, 0.4, texto_financeiro, 
                ha='center', va='center', fontsize=10, family='monospace', color=self.colors['text'],
                transform=ax5.transAxes)
        
        ax5.plot([0.5, 0.5], [0.2, 0.8], color=self.colors['light'], linewidth=2, transform=ax5.transAxes)
        
        ax5.text(0.75, 0.7, "CRONOGRAMA",
                ha='center', va='center', fontsize=11, fontweight='bold', color=self.colors['secondary'],
                transform=ax5.transAxes)
        
        texto_cronograma = (
            f"Prazo Total:   {self.resultados['dias_corridos']} dias\n"
            f"Entrega:       {self.resultados['data_entrega'].strftime('%d/%m/%Y')}\n"
            f"Carga Diária:  {self.dados['horas_dia']:.1f}h"
        )
        
        ax5.text(0.75, 0.4, texto_cronograma, 
                ha='center', va='center', fontsize=10, family='monospace', color=self.colors['text'],
                transform=ax5.transAxes)
        
        alerta = self.resultados['alerta_cronograma']
        cor_alerta = self.colors['success'] if '✅' in alerta else self.colors['warning']
        if '⚠️' in alerta and 'burnout' in alerta:
            cor_alerta = self.colors['danger']
            
        props = dict(boxstyle='round,pad=0.5', facecolor=cor_alerta, alpha=0.1, edgecolor=cor_alerta)
        ax5.text(0.5, 0.1, alerta, 
                ha='center', va='center', fontsize=10, fontweight='bold', 
                color=self.colors['text'], bbox=props, transform=ax5.transAxes)
        
        if salvar_arquivo:
            import os
            
            if not os.path.exists('graficos'):
                os.makedirs('graficos')
                
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            nome_arquivo = f'graficos/dashboard_freelance_{timestamp}.png'
            plt.savefig(nome_arquivo, dpi=300, bbox_inches='tight', facecolor='#f4f6f7')
            print(f"\n✅ Dashboard salvo como: {nome_arquivo}")
        
        plt.show()
        
        return fig
