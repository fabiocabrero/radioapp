## IC-7300 Station 0.3.1 (versão de teste)

Corrige a conexão com o IC-7300: antes, sem resposta do rádio, o app parecia conectado e não mostrava erro.

| Sistema | Arquivo |
|---|---|
| Windows 10/11 | `IC7300Station-Setup-0.3.1.exe` |
| macOS com chip Apple | `IC7300Station-0.3.1-macos-arm64.dmg` |
| macOS com Intel | `IC7300Station-0.3.1-macos-x64.dmg` |
| Linux x86-64 | `IC7300Station-0.3.1-linux-x64.AppImage` |

**O que mudou**

- Ao conectar, o app espera a resposta do rádio. Sem ela, desfaz a conexão e explica a causa provável: rádio sem resposta (porta, cabo, outro programa usando a porta), só eco (endereço CI-V), resposta de outro endereço ou velocidade (baud) diferente.
- Avisa quando o rádio para de responder no meio do uso.
- Status "Conectando…", "Conectado" e "Desconectado" de acordo com o botão.
- Hamlib: erro do rigctld vira mensagem legível.

**Se não conectar:** no rádio, *MENU > SET > Connectors > CI-V*: **CI-V USB Port = Unlink from [REMOTE]** e **CI-V USB Baud Rate = Auto**. No app, 115200 e endereço 94.

**Primeira abertura:** os arquivos não são assinados. No Windows, *Mais informações > Executar assim mesmo*. No macOS, arraste para Aplicativos, tente abrir e libere em *Ajustes do Sistema > Privacidade e Segurança*. No Linux, `chmod +x` no arquivo e execute; para a porta USB, entre no grupo `dialout`.

**Estado:** a correção da conexão foi testada com o simulador, ainda não com o rádio. **Toda a transmissão continua sem teste no ar**: teste TX só em carga fantasma, com baixa potência.

Confira os arquivos com o `SHA256SUMS.txt`.
