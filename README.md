# Multilaser M8 4G · ML-SO0AB · ANS182B.1

**Reparo documentado da partição `csci` para a tela P21WX-M30.** O aparelho voltou a ligar e o proprietário relatou funcionamento normal do sistema depois da gravação de uma única imagem de 1 MiB.

[Baixar o pacote de reparo](M8-P21WX-reparo.zip) · [Ler o guia técnico](guia-reparo.md) · [Conferir a configuração](csci_minima.txt)

> [!WARNING]
> Testado em uma única unidade. A imagem só é pertinente quando a partição `csci` estiver integralmente zerada e a placa, a tela e o driver forem compatíveis. Preserve uma cópia da própria unidade. Se houver dados na partição, não os sobrescreva. A gravação incorreta pode impedir o aparelho de ligar.

## O que aconteceu

Uma tentativa de instalar o sistema da placa B.3 em uma B.1 deixou o tablet sem imagem nem vibração. A interface MediaTek ainda respondia. Os sete registros de partida disponíveis terminavam na preparação da `csci`, e a leitura confirmou que toda a partição estava vazia.

O sufixo P21WX visível no painel correspondia a um único driver presente no carregador de inicialização. Quatro campos foram reconstruídos em um texto de 150 bytes, preenchido com zeros até o tamanho da partição. A leitura independente após a gravação coincidiu byte por byte. Não foi necessário formatar, reinstalar o Android ou gravar o preloader.

## Como reconhecer o caso

| Identificação | Unidade recuperada |
| --- | --- |
| Modelo e revisão | ML-SO0AB · ANS182B.1 |
| Painel | P21WX-M30 · 8 polegadas |
| Driver de tela | m867y_jd9365da_jl_m80n013p21wx_wxga |
| Plataforma e memória | MT6765 · eMMC RX1BMB |
| Android encontrado | 13 · SO0AB_GOV.V2_20260206 |
| Estado antes do reparo | csci com 1.048.576 bytes zerados |

## O que baixar

| Arquivo | Finalidade |
| --- | --- |
| [M8-P21WX-reparo.zip](M8-P21WX-reparo.zip) | Imagem, texto, guia e somas de verificação reunidos |
| [csci_minima.bin](csci_minima.bin) | Imagem exata que foi aplicada e relida |
| [csci_minima.txt](csci_minima.txt) | Quatro campos em texto simples para inspeção |
| [SHA256SUMS.txt](SHA256SUMS.txt) | SHA-256 da imagem e do texto |

O SHA-256 de csci_minima.bin deve ser `ac4a738f0985159dd11c34c44cfe69eb44c7e68a7f94ac1292d28c2fcdd215f1`. Se o valor for diferente, não use o arquivo. Para conferir pelo PowerShell, abra a pasta dos arquivos e execute o comando abaixo.

```powershell
(Get-FileHash -LiteralPath .\csci_minima.bin -Algorithm SHA256).Hash.ToLowerInvariant()
```

A configuração seleciona um driver que já existia no aparelho. Não inclui parâmetros de carga, bateria, temperatura, câmeras, sensores ou toque. O pacote não contém uma ROM de fábrica, um instalador ou uma ferramenta de desbloqueio.

## Antes de qualquer gravação

1. Compare o modelo da placa e a identificação do painel. Confira o driver na sua unidade.
2. Leia e guarde os dados originais. Verifique os limites da partição com as duas tabelas GPT do aparelho em reparo.
3. Confira o SHA-256 e siga o [guia técnico](guia-reparo.md) com uma assistência capacitada.
4. Releia a área após a gravação e compare o resultado. Teste o sistema e a tela.

## Sobre o sistema de referência

A versão do Android já presente na unidade coincide com a [cópia comunitária da B.3](https://www.reddit.com/r/AssistenciaTecnica/comments/1vy11xz/resolvido_hard_brick_no_multilaser_m8_4g_mlso0ab/) nas verificações realizadas. O arquivo dessa discussão pertence a outra revisão. Não é uma ROM de fábrica validada para a B.1. O reparo descrito aqui usou apenas a configuração de tela reconstruída.

## Contribuições

Relatos de outras revisões são bem-vindos. Informe apenas modelo, revisão, tipo de painel, estado da partição e resultado. Não envie backups pessoais, registros completos, números de série, IMEI ou fotos de etiquetas com identificadores.

Projeto independente da comunidade. Os nomes dos fabricantes identificam os aparelhos estudados.
