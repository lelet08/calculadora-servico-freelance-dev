import sys
import io
from calculadora_freelance import CalculadoraFreelance
from visualizacao import VisualizadorDados
from datetime import datetime

if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')


def test_calculadora():
    """Testa a calculadora com dados de exemplo"""
    print("\n" + "="*60)
    print("TESTE AUTOMATIZADO - CALCULADORA FREELANCE")
    print("="*60 + "\n")
    
    calc = CalculadoraFreelance()
    
    calc.dados_projeto = {
        'valor_hora': 100.0,
        'horas_projeto': 160.0,
        'porcentagem_imposto': 15.0,
        'valor_contabilidade': 200.0,
        'custo_insumos': 150.0,
        'horas_dia': 8.0,
        'trabalha_fim_semana': False,
        'trabalha_feriados': False,
        'data_inicio': datetime(2025, 12, 1)
    }
    
    print("Dados de Teste:")
    print(f"   Valor/hora: R$ {calc.dados_projeto['valor_hora']:.2f}")
    print(f"   Horas totais: {calc.dados_projeto['horas_projeto']:.1f}h")
    print(f"   Imposto: {calc.dados_projeto['porcentagem_imposto']:.1f}%")
    print(f"   Contabilidade: R$ {calc.dados_projeto['valor_contabilidade']:.2f}/mes")
    print(f"   Insumos: R$ {calc.dados_projeto['custo_insumos']:.2f}/mes")
    print(f"   Horas/dia: {calc.dados_projeto['horas_dia']:.1f}h")
    print(f"   Data inicio: {calc.dados_projeto['data_inicio'].strftime('%d/%m/%Y')}")
    
    print("\nExecutando calculos...")
    calc.calcular_custos()
    calc.analisar_cronograma()
    
    print("\nVerificando Resultados:")
    
    assert calc.resultados['valor_bruto'] == 16000.0, "Erro no calculo do valor bruto"
    print(f"   [OK] Valor bruto: R$ {calc.resultados['valor_bruto']:,.2f}")
    
    assert calc.resultados['valor_imposto'] == 2400.0, "Erro no calculo do imposto"
    print(f"   [OK] Imposto: R$ {calc.resultados['valor_imposto']:,.2f}")
    
    assert calc.resultados['dias_trabalho'] == 20, "Erro no calculo dos dias de trabalho"
    print(f"   [OK] Dias de trabalho: {calc.resultados['dias_trabalho']} dias")
    
    assert 'data_entrega' in calc.resultados, "Data de entrega nao calculada"
    print(f"   [OK] Data de entrega: {calc.resultados['data_entrega'].strftime('%d/%m/%Y')}")
    
    assert 'margem_lucro' in calc.resultados, "Margem de lucro nao calculada"
    print(f"   [OK] Margem de lucro: {calc.resultados['margem_lucro']:.1f}%")
    
    calc.exibir_resumo()
    
    print("\nGerando visualizacoes de teste...")
    visualizador = VisualizadorDados(calc.dados_projeto, calc.resultados)
    visualizador.gerar_dashboard(salvar_arquivo=True)
    
    print("\n" + "="*60)
    print("TODOS OS TESTES PASSARAM COM SUCESSO!")
    print("="*60 + "\n")


if __name__ == "__main__":
    try:
        test_calculadora()
    except AssertionError as e:
        print(f"\nERRO NO TESTE: {str(e)}")
        sys.exit(1)
    except Exception as e:
        print(f"\nERRO INESPERADO: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
