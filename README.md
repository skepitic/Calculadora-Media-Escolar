# 🎓 Sistema de Gestão Escolar (Média por Matéria)

Este é um script em **Python** desenvolvido para facilitar o lançamento de notas e o cálculo de desempenho acadêmico. O diferencial deste sistema é a capacidade de gerenciar múltiplas matérias e múltiplas notas por disciplina para cada aluno.

## 🚀 Funcionalidades

* **Configuração Dinâmica:** O usuário define quais matérias serão avaliadas no início da execução.
* **Múltiplas Avaliações:** Permite definir quantas notas compõem a média de cada disciplina.
* **Processamento em Lote:** Cadastra vários alunos em uma única sessão.
* **Relatório Detalhado:** Gera um resumo final com:
    * Média individual por matéria.
    * Status de aprovação (Corte: Nota 7.0).

## 🛠️ Como o Código Estrutura os Dados

O programa utiliza um conceito de **Laços Aninhados** (Nested Loops) para organizar a hierarquia da escola:



1.  **Loop Principal (`while`):** Gerencia o cadastro de cada **Aluno**.
2.  **Loop de Matérias (`for`):** Percorre a lista de disciplinas configuradas.
3.  **Loop de Notas (`for`):** Solicita cada uma das notas daquela disciplina específica.

## 📋 Pré-requisitos

* Python 3.x instalado.

## 💻 Como Usar

1.  Execute o arquivo:
    ```bash
    python nome_do_seu_arquivo.py
    ```
2.  **Configuração:** Digite as matérias separadas por vírgula (ex: Matemática, História).
3.  **Avaliações:** Informe quantas notas serão usadas para calcular a média (ex: 2).
4.  **Lançamento:** * Digite o nome do aluno.
    * Insira as notas conforme solicitado.
5.  **Finalização:** Digite `sair` no campo do nome para gerar o relatório final.

## 🧠 Lógica de Cálculo

A média é calculada de forma aritmética simples:

$$\text{Média} = \frac{\sum \text{Notas}}{\text{Quantidade de Notas}}$$

Onde:
* **Aprovado:** Média $\ge 7.0$
* **Reprovado:** Média $< 7.0$

## 🚧 Melhorias Futuras (Roadmap)

Como parte da evolução do projeto, planeja-se:
- [ ] Implementar pesos diferentes para cada nota.
- [ ] Exportar o relatório final para um arquivo `.txt` ou `.csv`.

---

**Desenvolvido por:** [skepitic]