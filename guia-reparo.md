# Como o M8 4G voltou a ligar com a recuperação da partição `csci`

[Voltar ao projeto](README.md) · [Imagem de 1 MiB](csci_minima.bin) · [Configuração em texto](csci_minima.txt) · [Somas SHA-256](SHA256SUMS.txt)

Após uma tentativa de instalar o sistema da placa ANS182B.3 em uma ANS182B.1, o tablet ficou sem imagem e sem vibração. O computador ainda reconhecia a interface USB da MediaTek. O sistema passou nas verificações de integridade, mas a partição `csci`, que guarda configurações de hardware, estava inteiramente zerada.

**O tablet voltou a ligar após a gravação exclusiva da `csci`.** O proprietário testou o sistema e relatou funcionamento normal. O reparo preservou a instalação do Android. O arquivo csci_minima.bin contém somente a configuração reconstruída para a tela identificada neste caso.

> [!WARNING]
> Resultado observado em uma única unidade. Se o aparelho já inicia, se a tela é diferente ou se a sua `csci` contém dados, não aplique esta imagem. Uma configuração de tela incorreta pode deixar o aparelho sem imagem. Um endereço de gravação incorreto pode sobrescrever outra partição.

## O que identifica a unidade

| Item | Evidência do reparo |
| --- | --- |
| Modelo | Multilaser M8 4G · ML-SO0AB |
| Placa | ANS182B.1, conforme identificação do proprietário |
| Marcação parcial da tela | `P21WX-M30` |
| Driver encontrado em `lk_a` | `m867y_jd9365da_jl_m80n013p21wx_wxga` |
| Plataforma | MediaTek MT6765, código de hardware `0x0766` |
| Armazenamento | eMMC RX1BMB, setores lógicos de 512 bytes |
| Sistema que já estava gravado | Android 13 · `SO0AB_GOV.V2_20260206` |
| Interfaces USB observadas | BootROM `0E8D:0003` e PreLoader `0E8D:2000` |

O [catálogo do Multilaser Sync](https://multilasersync.com.br/tablet-m8-4g.html) lista várias versões do M8 4G. Na data do reparo, o código ML-SO0AB não aparecia entre elas. Confira a identificação física da placa e da tela. O nome exibido pelo Android pode vir de uma gravação anterior.

## Como se chegou ao diagnóstico

1. **Comunicação USB.** O Windows detectou a interface PreLoader por alguns segundos. O driver MediaTek VCOM permitiu a leitura pelo SP Flash Tool. Nesta unidade, bastou conectar o USB sem apertar botões. A porta COM é atribuída pelo computador.
2. **Estado do Android.** As verificações do [Android Verified Boot](https://android.googlesource.com/platform/external/avb/+/refs/heads/main/README.md) passaram para `boot`, `dtbo`, `product`, `system` e `vendor`. As chaves incorporadas às imagens permitiram verificar a consistência interna. A compatibilidade com a placa depende de outra análise. O conjunto A estava selecionado e o B não tinha uma segunda instalação inicializável.
3. **Registros de partida.** Os sete registros disponíveis em `expdb` terminavam na reserva de memória identificada por `csci_get_load_addr`. Essa linha indicava onde investigar. A leitura da partição revelou 1.048.576 bytes iguais a zero, sem nenhum parâmetro de hardware.
4. **Comparação com a B.3.** O pacote comunitário consultado continha `csci.bin`, mas o arquivo de instalação, chamado *scatter*, indicava `file_name: NONE` e `is_download: false` para essa partição. Uma formatação seguida de gravação com essa seleção poderia deixá-la vazia. O histórico disponível não permite afirmar que essa foi a sequência usada.
5. **Identificação da tela.** A sequência `P21WX` visível na tela correspondia a uma única opção entre os drivers presentes em `lk_a`. A lista de painéis da configuração comunitária também identificava essa opção como uma tela de 8 polegadas. O painel selecionado por padrão naquela cópia era outro.

## O que há no arquivo

O [texto de referência](csci_minima.txt) tem 150 bytes. A [imagem gravada](csci_minima.bin) contém esse texto no início, seguido de bytes zero até completar 1 MiB. O texto abaixo mostra os quatro campos. Para comparar os bytes, use os arquivos originais, pois um editor pode alterar as tabulações e as quebras de linha.

```text
csci.start
uart.print.enable	0
ro.weibu.brightness.disable_gamma	1
lcm.driver.name	m867y_jd9365da_jl_m80n013p21wx_wxga
lk_lcm_brightness	100
csci.end
```

O campo `lcm.driver.name` seleciona um driver já presente no carregador de inicialização. A imagem não instala um driver novo. Os demais campos registram as opções de saída pela interface serial e de brilho usadas no teste.

**Por que não copiar toda a configuração da B.3?** O parâmetro `battery_cv` da cópia comunitária especificava 4,35 V. Nas árvores de dispositivos lidas em `boot_a` e `lk_a`, o valor era 4,20 V. Não havia confirmação do limite de carga da bateria instalada. O arquivo mínimo deixa de fora parâmetros de bateria, carregamento, temperatura, câmeras, toque e sensores. Esses valores são observações do diagnóstico e não recomendações de ajuste.

## Roteiro para uma assistência técnica

### 1. Comece pela leitura

Use uma ferramenta compatível com a plataforma e com leitura seletiva da eMMC. No caso documentado, foi usado o modo *Readback* do SP Flash Tool. Confirme a comunicação estável e a identidade do aparelho. Se a porta só aparece por instantes, prepare a leitura antes de conectar o cabo.

- Guarde em local privado as duas tabelas de partições, as regiões de inicialização e a imagem integral da `csci` da própria unidade. Preserve também os demais dados necessários ao reparo.
- Repita a leitura da `csci` e compare as cópias. Se a leitura falhar ou as cópias divergirem, investigue a conexão e a memória antes de continuar.
- Verifique se todos os bytes estão zerados. Um arquivo que começa com zeros pode ter dados válidos em outra posição. Preserve qualquer conteúdo existente.
- Confira se o painel e o driver correspondem entre si. Se não puder confirmar o painel ou localizar o driver na unidade, interrompa o procedimento.

### 2. Confira a posição e os limites

Leia a [tabela de partições GPT](https://uefi.org/specs/UEFI/2.11/05_GUID_Partition_Table_Format.html) da própria eMMC. Compare as entradas principal e reserva, confira os CRCs e verifique se o intervalo de `csci` fica dentro da área de usuário e não se sobrepõe às partições vizinhas. O LBA é o número do setor lógico. O setor final faz parte da partição.

| Medida | Somente na unidade deste relato |
| --- | --- |
| Região física | `EMMC_USER` |
| Primeiro e último setores da `csci` | 649.216 a 651.263 |
| Início em bytes | `0x13D00000` |
| Comprimento | `0x100000` = 1.048.576 bytes |
| Primeiro byte da partição seguinte, `logo` | `0x13E00000` |

Calcule o início multiplicando o primeiro LBA pelo tamanho do setor. Para obter o comprimento, multiplique a quantidade de setores, `último LBA − primeiro LBA + 1`, pelo tamanho do setor. Se a ferramenta pedir um comprimento, não informe o endereço final. **Nunca reutilize os endereços da tabela sem medir a unidade em reparo.**

Neste caso, as duas cópias da GPT coincidiam. A entrada distante `flashinfo` apresentava uma inconsistência de limites. O intervalo da `csci` foi verificado separadamente. A GPT permaneceu intacta. Se houver qualquer dúvida sobre o mapa da sua unidade, pare antes de gravar.

### 3. Valide a imagem no computador

No PowerShell, abra a pasta do projeto e confira o tamanho e o SHA-256 do arquivo. Os comandos abaixo apenas leem arquivos locais.

```powershell
$imagem = '.\csci_minima.bin'
(Get-Item -LiteralPath $imagem).Length
(Get-FileHash -LiteralPath $imagem -Algorithm SHA256).Hash.ToLowerInvariant()
```

O tamanho esperado é `1048576` e o SHA-256 é `ac4a738f0985159dd11c34c44cfe69eb44c7e68a7f94ac1292d28c2fcdd215f1`. Se algum valor divergir, descarte essa cópia e confira o [manifesto de integridade](SHA256SUMS.txt).

### 4. Restrinja a intervenção à partição confirmada

Com o backup verificado e alimentação estável, o técnico selecionou a função *Write Memory* do SP Flash Tool, a região de usuário da eMMC e somente a imagem binária da `csci`. Conferiu o início e o comprimento em bytes com a leitura anterior. Não houve formatação, troca de conjunto de boot, atualização completa nem gravação da GPT, das regiões BOOT1 e BOOT2 ou do Android.

Se a ferramenta exigir formatação ou a inclusão de outras imagens, interrompa a operação. Durante uma gravação em curso, não mova o cabo nem interrompa a alimentação.

### 5. Releia e teste

Após a ferramenta concluir a operação, reconecte o aparelho para uma leitura independente da mesma região. Salve a nova leitura em outro arquivo, preservando a cópia anterior. Se o nome escolhido for `csci_relida.bin`, compare os dois arquivos no computador.

```powershell
$original = Get-FileHash -LiteralPath '.\csci_minima.bin' -Algorithm SHA256
$relida = Get-FileHash -LiteralPath '.\csci_relida.bin' -Algorithm SHA256
$original.Hash -eq $relida.Hash
```

O resultado esperado é `True`. Neste reparo, a releitura também coincidiu byte por byte. A GPT primária e os primeiros 256 KiB de BOOT1, onde estava o preloader, permaneceram iguais às cópias anteriores.

Teste a partida, a imagem, o brilho e o toque em toda a tela. Confira Wi-Fi, áudio e câmeras. Reinicie uma vez para confirmar que o resultado persiste. Se a tela continuar apagada, guarde os novos registros e reavalie o diagnóstico. Uma leitura idêntica confirma a gravação, mas não garante que o painel escolhido seja adequado. Evite repetir a gravação às cegas ou experimentar imagens de outras revisões.

## Como relatar outro caso

Informe o modelo, a revisão da placa, a marcação do painel, o tipo de memória, o estado inicial da `csci` e o resultado do teste. Deixe de fora números de série, IMEI, fotos de etiquetas completas, cópias da memória e registros brutos do aparelho.


## Fontes e contexto

- [Discussão sobre o ML-SO0AB com a placa B.1](https://www.reddit.com/r/AssistenciaTecnica/comments/1wxu84r/procuro_romdump_original_do_multilaser_m8_4g/). A identificação da memória nesta unidade foi confirmada por leitura independente.
- [Relato da comunidade sobre a placa B.3](https://www.reddit.com/r/AssistenciaTecnica/comments/1vy11xz/resolvido_hard_brick_no_multilaser_m8_4g_mlso0ab/). Serviu para comparar as imagens e identificar alternativas de tela. O painel padrão do arquivo B.3 era diferente do que funcionou aqui. Não use uma formatação completa como etapa deste reparo.
- [Catálogo do M8 4G no Multilaser Sync](https://multilasersync.com.br/tablet-m8-4g.html). Consulte a revisão antes de escolher qualquer software do fabricante.
- [Android Verified Boot](https://android.googlesource.com/platform/external/avb/+/refs/heads/main/README.md) e [estrutura da GPT](https://uefi.org/specs/UEFI/2.11/05_GUID_Partition_Table_Format.html). Referências técnicas para integridade de imagens e limites das partições.

[Voltar ao projeto](README.md)
