from calculadora_freelance import CalculadoraFreelance
from visualizacao import VisualizadorDados


def main():
    print("\n" + "="*60)
    print("   CALCULADORA DE SERVIÇOS FREELANCE - PROGRAMADOR")
    print("="*60)
    print("\nBem-vindo! Esta ferramenta irá ajudá-lo a calcular")
    print("o valor do seu projeto freelance e analisar o cronograma.\n")
    
    calc = CalculadoraFreelance()
    
    try:
        calc.coletar_dados_financeiros()
        
        calc.coletar_dados_cronograma()
        
        print("\n⏳ Calculando...")
        calc.calcular_custos()
        calc.analisar_cronograma()
        
        calc.exibir_resumo()
        
        while True:
            gerar_graficos = input("📊 Deseja gerar os gráficos de análise? (s/n): ").lower().strip()
            if gerar_graficos in ['s', 'n', 'sim', 'não', 'nao']:
                gerar_graficos = gerar_graficos in ['s', 'sim']
                break
            print("❌ Por favor, responda 's' para sim ou 'n' para não!")
        
        if gerar_graficos:
            print("\n📈 Gerando visualizações...")
            visualizador = VisualizadorDados(calc.dados_projeto, calc.resultados)
            visualizador.gerar_dashboard()
        
        print("\n✅ Processo concluído com sucesso!")
        print("="*60 + "\n")
        
    except KeyboardInterrupt:
        print("\n\n❌ Operação cancelada pelo usuário.")
    except Exception as e:
        print(f"\n❌ Erro: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
