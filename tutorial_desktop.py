#!/usr/bin/env python3
"""Tutorial do GitHub Desktop em modo demonstração.

Mostra os passos principais (clonar, branch, commit, push) e faz um
quiz de verificação com respostas de exemplo. Sem entrada do usuário.

Como rodar:  python3 tutorial_desktop.py
Autoteste:   python3 tutorial_desktop.py --teste
"""
import sys

PASSOS = [
    ("1. Clonar", "File > Clone repository: escolha o repositório e a pasta local."),
    ("2. Branch", "Current Branch > New Branch: crie uma branch para a sua tarefa."),
    ("3. Alterar", "Edite os arquivos no seu editor; o Desktop mostra as mudanças."),
    ("4. Commit", "Escreva um resumo claro e clique em 'Commit to <branch>'."),
    ("5. Push", "Clique em 'Push origin' para enviar os commits ao GitHub."),
    ("6. Pull Request", "Branch > Create Pull Request para pedir revisão e merge."),
]

QUIZ = [
    ("Qual botão envia os commits para o GitHub?", "push origin"),
    ("Onde você cria uma branch nova?", "current branch"),
    ("O que você escreve antes de confirmar um commit?", "resumo"),
]


def mostrar_passos():
    print("🖥️  Tutorial GitHub Desktop — passo a passo\n")
    for titulo, descricao in PASSOS:
        print(f"{titulo}\n   {descricao}")
    print()


def corrigir_quiz(respostas):
    """Retorna (acertos, total) comparando respostas com o gabarito."""
    acertos = 0
    for (_, gabarito), resposta in zip(QUIZ, respostas):
        if gabarito.lower() in resposta.strip().lower():
            acertos += 1
    return acertos, len(QUIZ)


def rodar_quiz_demo():
    respostas_exemplo = ["Push origin", "No menu Current Branch", "Um resumo do commit"]
    print("❓ Quiz de verificação (respostas de exemplo):")
    for (pergunta, _), resposta in zip(QUIZ, respostas_exemplo):
        print(f"   P: {pergunta}")
        print(f"   R: {resposta}")
    acertos, total = corrigir_quiz(respostas_exemplo)
    print(f"\n🏆 Resultado do quiz: {acertos}/{total} acertos")
    return acertos, total


def demo():
    mostrar_passos()
    acertos, total = rodar_quiz_demo()
    if acertos == total:
        print("✅ Tutorial concluído: você já sabe o fluxo básico do GitHub Desktop!")
    return acertos


def teste():
    assert len(PASSOS) == 6
    assert "clonar" in PASSOS[0][0].lower()
    assert corrigir_quiz(["push origin", "current branch", "resumo"]) == (3, 3)
    assert corrigir_quiz(["não sei", "não sei", "não sei"]) == (0, 3)
    assert corrigir_quiz(["Push Origin!", "x", "resumo claro"]) == (2, 3)
    print("OK - tutorial_desktop.py: todos os testes passaram")


if __name__ == "__main__":
    if "--teste" in sys.argv:
        teste()
    else:
        demo()
