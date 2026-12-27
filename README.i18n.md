# RF4 interface localization / Localização da interface

## English

This non-commercial localization adds a persistent language selector at the top of the existing configuration window: **简体中文**, **English** or **Português (Brasil)**. Choose a language and press **Apply language** (stop the program before changing it). The interface is rebuilt in the chosen language.

The configuration window's labels, options, dialogs, tooltips, headings and status bar are localized. The game still needs the original Chinese game UI because detection logic and OCR are unchanged. Backend diagnostic logs and game item names retain their original language. This is a translation only; it does not change gameplay automation, and must only be used where permitted.

The upstream license (modified MIT, non-commercial only) remains in LICENSE. Upstream: https://github.com/CoderMzx/RussianFishing4-Script.

## Português (Brasil)

Esta localização não comercial adiciona um seletor permanente de idioma no topo da janela de configuração original: **简体中文**, **English** ou **Português (Brasil)**. Escolha o idioma e pressione **Aplicar idioma** (pare o programa antes de mudar). A interface é reconstruída no idioma selecionado.

Os rótulos, opções, diálogos, dicas, títulos e barra de status da janela de configuração foram traduzidos. O jogo ainda precisa estar em chinês porque a lógica de detecção e o OCR permanecem iguais. Os registros de diagnóstico internos e os nomes de itens do jogo permanecem no idioma original. Esta alteração trata somente da tradução; não modifica a automação do jogo e deve ser usada apenas onde permitido.

A licença original (MIT modificada, somente uso não comercial) permanece em LICENSE. Projeto original: https://github.com/CoderMzx/RussianFishing4-Script.

## Tests / Testes

Run the localization-only test suite with `python -m unittest discover -s tests`. It does not launch the game or send gameplay inputs.
