# Registro de Equiparação: Web (PWA) × Terminal Linux

Este documento registra a unificação completa entre a camada **Web (PWA)** e a versão de **Terminal Linux** (`exameshell` / `python3 -m piscina`), compartilhando a mesma fonte de verdade em [`piscina/unificado.py`](../piscina/unificado.py).

## Status Atual: 100% Equiparado

* **184 exercícios unificados** com nomes em inglês/originais da referência [`ArthurAlbo821/42-exam`](https://github.com/ArthurAlbo821/42-exam/tree/main/data/exercises) e dos PDFs oficiais (`C00`–`C10`), todos com soluções de referência válidas.
* **15 temas**. Os módulos `C00`–`C08` seguem a ordem dos PDFs. `C09`–`C13` mantêm os grupos complementares, e **Variados** reúne os demais exercícios.
* **Labels e filtro de dificuldade (`Fácil`, `Médio`, `Avançado`)**:
  * Na **Web**: dropdown **Dificuldade** combinado com **Tema** + badges visuais.
  * No **Terminal Linux**: opção **3. Filtrar por dificuldade** no menu de treino e flag `--dificuldade facil|medio|avancado` (combinável com `--treino C00..C13`), além da exibição de módulo e dificuldade no `status` e no `subject`.
* **Formatação dos *Subjects***: padrão 42 (`Assignment name`, `Expected files`, `Allowed functions`, separador de 80 traços, protótipo e exemplos `$> ./<nome> ... | cat -e`).
* **Suporte a exercícios somente `.h`** (`ft.h`, `ft_boolean.h`, `ft_abs.h`, `ft_point.h`) tanto no corretor WebAssembly (`web/compile-c.js`) quanto no corretor local GCC (`piscina/corretor.py`).
* **Compatibilidade retroativa**: rascunhos salvos no navegador (`RENOMEADOS`) e chamadas de terminal com nomes antigos em português (`exameshell --treino linha_de_onda`) continuam funcionando automaticamente.
