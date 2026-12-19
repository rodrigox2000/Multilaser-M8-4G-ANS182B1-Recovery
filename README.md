# Multilaser M8 4G · ML-SO0AB · ANS182B.1

**Reparo documentado da partição `csci` para a tela P21WX-M30.** O aparelho voltou a ligar e o proprietário relatou funcionamento normal do sistema depois da gravação de uma única imagem de 1 MiB.

[Abrir a página e conferir a imagem](https://rodrigox2000.github.io/Multilaser-M8-4G-ANS182B1-Recovery/) · [Baixar o pacote de reparo](M8-P21WX-reparo.zip) · [Ler o guia técnico](guia-reparo.md) · [Conferir a configuração](csci_minima.txt)

> [!WARNING]
> Testado em uma única unidade. A imagem só é pertinente quando a partição `csci` estiver integralmente zerada e a placa, a tela e o driver forem compatíveis. Preserve uma cópia da própria unidade. Se houver dados na partição, não os sobrescreva. A gravação incorreta pode impedir o aparelho de ligar.

## Firmware do tablet em funcionamento · v1.1.0

**[Firmware pós-reparo · 7z · 1,65 GB](https://github.com/rodrigox2000/Multilaser-M8-4G-ANS182B1-Recovery/releases/download/v1.1.0/ML-SO0AB-ANS182B1-P21WX-Android13-v1.1.0.7z)** · [Inventário das 16 imagens](https://github.com/rodrigox2000/Multilaser-M8-4G-ANS182B1-Recovery/releases/download/v1.1.0/INVENTARIO.csv) · [Todos os arquivos da versão](https://github.com/rodrigox2000/Multilaser-M8-4G-ANS182B1-Recovery/releases/tag/v1.1.0)

Após o teste do Android, uma nova leitura confirmou as 15 imagens já publicadas e a configuração `csci` corrigida. O pacote reúne as 16 imagens, um mapa parcial com todas as opções de gravação desativadas, um manifesto SHA-256 e o guia offline. O arquivo `BOOT1_bruto.bin` foi mantido à parte para comparação.

**SHA-256 do pacote 7z**

`d4b744407674044d1c777f28c59c3562772b415189b87fdc8b00dbf75a53e192`

O aparelho usava o sistema da B.3 na placa B.1. A configuração da tela foi reconstruída. Este conjunto não é a ROM original de fábrica. Não foi testada uma restauração em memória vazia. Se o tablet já inicia, guarde o arquivo sem regravá-lo.

Consulte o [relatório pós-reparo](leitura-pos-reparo.md) para ver o conteúdo, os testes e os limites desta versão.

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
| [SHA256SUMS.txt](SHA256SUMS.txt) | SHA-256 das imagens de configuração, do texto e das ferramentas |
| [MT6765_Android_scatter.txt](MT6765_Android_scatter.txt) | Descrição de diagnóstico com todas as entradas de gravação desativadas |
| [conferir_gpt.py](conferir_gpt.py) | Confere o mapa a partir das duas leituras locais da GPT |
| [Conferir-Reparo.ps1](Conferir-Reparo.ps1) | Compara a imagem e as leituras anterior e posterior |
| [reconstruir_csci.py](reconstruir_csci.py) | Reproduz no PC o arquivo binário a partir do texto |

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

## Publicação anterior · Referência B.3 · v1.0.0

Arquivos preservados antes do reparo. São uma cópia parcial do sistema encontrado, sem imagens vazias, tabelas GPT, partições pessoais, identificadores de rede ou configuração anterior do tablet. Não são uma ROM de fábrica da placa B.1 e não incluem instalador. A gravação em conjunto não foi testada. Quem busca apenas a correção da tela precisa somente do pacote de reparo.

- [Android 13 · partição super · 2 089,9 MB](https://github.com/rodrigox2000/Multilaser-M8-4G-ANS182B1-Recovery/releases/download/v1.0.0/ML-SO0AB-sistema-B3.zip) · SHA-256 `2f02d29e67f511468b8d178abef912f2715007989a4c438ef77bb9b60a839b03`

- [Inicialização e firmware do modem · 68,0 MB](https://github.com/rodrigox2000/Multilaser-M8-4G-ANS182B1-Recovery/releases/download/v1.0.0/ML-SO0AB-inicializacao-B3.zip) · SHA-256 `34ff1cac40d7c8a6a4b56a587bce354d99672a7ec9cc9fb5ca182c0a6f00145a`

[Discussão da comunidade sobre a versão B.3](https://www.reddit.com/r/AssistenciaTecnica/comments/1vy11xz/resolvido_hard_brick_no_multilaser_m8_4g_mlso0ab/).

## Contribuições

Relatos de outras revisões são bem-vindos. Informe apenas modelo, revisão, tipo de painel, estado da partição e resultado. Não envie backups pessoais, registros completos, números de série, IMEI ou fotos de etiquetas com identificadores.

Projeto independente da comunidade. Os nomes dos fabricantes identificam os aparelhos estudados.
