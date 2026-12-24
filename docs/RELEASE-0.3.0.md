## IC-7300 Station 0.3.0 (versão de teste)

Primeira versão para **Windows, macOS e Linux**. Não precisa instalar Python.

| Sistema | Arquivo |
|---|---|
| Windows 10/11 | `IC7300Station-Setup-0.3.0.exe` |
| macOS com chip Apple | `IC7300Station-0.3.0-macos-arm64.dmg` |
| macOS com Intel | `IC7300Station-0.3.0-macos-x64.dmg` |
| Linux x86-64 | `IC7300Station-0.3.0-linux-x64.AppImage` |

**Primeira abertura:** os arquivos não são assinados. No Windows, *Mais informações > Executar assim mesmo*. No macOS, arraste para Aplicativos, tente abrir e libere em *Ajustes do Sistema > Privacidade e Segurança*. No Linux, `chmod +x` no arquivo e execute; para a porta USB, entre no grupo `dialout`.

**Estado:** recepção validada num IC-7300 real, só no Windows. No macOS e no Linux o app passou nos testes automáticos com o simulador, mas **ainda não foi testado com rádio**. **Toda a transmissão continua sem teste no ar**: teste TX só em carga fantasma, com baixa potência.

**Só no Windows:** localização automática e instalação de programas pelo `winget`. No macOS e no Linux, informe o grid e instale os outros programas pela página oficial.

Confira os arquivos com o `SHA256SUMS.txt`.
