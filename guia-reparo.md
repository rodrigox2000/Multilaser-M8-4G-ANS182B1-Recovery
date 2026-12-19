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

### 1. Prepare a bancada e identifique a porta USB

O reparo usou o **MediaTek SP Flash Tool v5.2216.00**, fornecido no pacote Multilaser Sync, em um PC com Windows 10 de 64 bits. O programa foi executado em modo de console com o esquema XML 2.0. Os campos abaixo identificam as operações reais. Os nomes e a disponibilidade dos controles gráficos variam entre versões. A seção “Como usar os arquivos do pacote” reúne os comandos dos verificadores opcionais para as etapas 3, 5, 7 e 9.

1. Extraia o pacote deste projeto em uma pasta. Mantenha a imagem do projeto, a cópia original do tablet e a releitura posterior em locais separados. Em cada operação, confira se o destino é um arquivo novo.
2. Feche os programas que possam usar a porta do tablet. Abra o **Gerenciador de Dispositivos** do Windows e observe **Portas (COM e LPT)** e **Outros dispositivos**. Use cabo de dados em porta USB direta.
3. Com o tablet desligado, conecte o cabo sem apertar botões. Na unidade testada, o modo PreLoader apareceu por poucos segundos. Em **Propriedades → Detalhes → IDs de Hardware**, procure `VID_0E8D&PID_2000`. O identificador `VID_0E8D&PID_0003` indica outro modo, BootROM.
4. Se aparecer `MT65xx Preloader` sem porta COM, verifique o driver. No caso documentado, o **MediaTek PreLoader USB VCOM (Android) 3.0.1504.0** do [Catálogo do Microsoft Update](https://www.catalog.update.microsoft.com/Search.aspx?q=USB%5CVID_0E8D%26PID_2000) resolveu a detecção. Confira o ID, a compatibilidade com o Windows e a assinatura do pacote. Anote a porta que o seu Windows atribuir.
5. Desconecte o cabo antes de preparar a próxima leitura. A porta pode desaparecer normalmente enquanto o aparelho procura um programa de comunicação. Quedas durante a transferência exigem diagnóstico antes de qualquer gravação.

Neste caso, a bateria já estava desconectada. A bancada utilizou alimentação USB e a opção `WithoutBattery`. Essa descrição registra a condição do ensaio. Não é preciso abrir o tablet ou alterar a alimentação para imitar o teste. Se a alimentação não estiver estável, interrompa a preparação.

### 2. Prepare o SP Flash Tool apenas para leitura

Abra uma sessão nova e confira os campos antes de conectar o tablet. O *Download Agent* (DA) é o componente que comunica a ferramenta com a memória. O arquivo *scatter* descreve a plataforma e as regiões de armazenamento.

| Campo | Configuração observada no reparo |
| --- | --- |
| Plataforma e armazenamento | `MT6765` e `EMMC` |
| Download Agent | `MTK_AllInOne_DA.bin` do mesmo pacote da ferramenta |
| Scatter | Descrição mínima de diagnóstico para MT6765 e eMMC, sem imagens habilitadas |
| Conexão | `BromUSB`, porta PreLoader detectada, `high-speed` desativado |
| Verificação de transferência | `checksum-level` definido como `usb` |
| Operação inicial | `Readback`, leitura física |

No arquivo de diagnóstico MT6765_Android_scatter.txt, incluído no ZIP de reparo, as entradas `preloader` e `pgpt` estavam desativadas, com `file_name: NONE` e `is_download: false`. O endereço da `csci` viria da leitura da própria memória. Não carregue uma lista de gravação de outra revisão. Caso não tenha a ferramenta, o DA e uma descrição compatível com a plataforma, pare nesta etapa.

Na interface gráfica da família v5, abra **Readback** e use **Add** para criar uma leitura. Clique duas vezes na linha, escolha onde salvar o arquivo e configure **Region**, **Start Address** e **Length**. Selecione a base hexadecimal para valores com prefixo `0x`. Confira a linha, inicie **Read Back** e só então conecte o aparelho desligado. Espere o término antes de retirar o cabo. Repita esse processo para cada leitura solicitada abaixo.

### 3. Leia e confira as duas tabelas GPT

1. Consulte a capacidade da região `EMMC_USER` e o tamanho do setor lógico reportados pela ferramenta. A capacidade nominal impressa na caixa não tem a precisão necessária.
2. Leia o início da região `EMMC_USER` a partir do byte zero. Nesta unidade, `0x8000` bytes cobriram o cabeçalho e todas as entradas da GPT primária. Salve em `gpt_principal.bin`.
3. Com um leitor de GPT em modo de inspeção, confira a assinatura `EFI PART`, a posição da tabela, a quantidade de entradas e o tamanho de cada uma. Se o trecho inicial não contiver todas as entradas, amplie a leitura. Não aceite correções automáticas.
4. Localize o cabeçalho de reserva pelo LBA alternativo indicado no cabeçalho primário. Confira se ele corresponde ao último setor lógico da região. Leia o trecho final que contém a tabela de reserva e seu cabeçalho. Nesta unidade, a leitura começou em `capacidade de EMMC_USER − 0x8000` e abrangeu os últimos 32 KiB. Salve em `gpt_reserva.bin`.
5. Verifique o CRC32 de cada cabeçalho e de cada conjunto de entradas. Os cabeçalhos têm posições de origem e reserva invertidas, portanto os dois arquivos completos podem ter hashes diferentes. As entradas devem concordar em nomes, setores iniciais e finais.

### 4. Calcule o intervalo da csci e confira as vizinhas

Leia a [tabela de partições GPT](https://uefi.org/specs/UEFI/2.11/05_GUID_Partition_Table_Format.html) da própria eMMC. Compare as entradas principal e reserva, confira os CRCs e verifique se o intervalo de `csci` fica dentro da área de usuário e não se sobrepõe às partições vizinhas. O LBA é o número do setor lógico. O setor final faz parte da partição.

| Medida | Somente na unidade deste relato |
| --- | --- |
| Região física | `EMMC_USER` |
| Primeiro e último setores da `csci` | 649.216 a 651.263 |
| Início em bytes | `0x13D00000` |
| Comprimento | `0x100000` = 1.048.576 bytes |
| Primeiro byte da partição seguinte, `logo` | `0x13E00000` |

Calcule o início multiplicando o primeiro LBA pelo tamanho do setor. Para obter o comprimento, multiplique a quantidade de setores, `último LBA − primeiro LBA + 1`, pelo tamanho do setor. Se a ferramenta pedir um comprimento, não informe o endereço final. **Nunca reutilize os endereços da tabela sem medir a unidade em reparo.**

Nesta unidade, a conta foi `(651263 − 649216 + 1) × 512 = 1048576` bytes. A entrada anterior, `nvram`, terminava no setor 649.215. A seguinte, `logo`, começava no setor 651.264. O primeiro byte depois da `csci` coincidiu exatamente com o início de `logo`.

As duas tabelas continham as mesmas 49 entradas em uso. A entrada distante `flashinfo` apresentava uma inconsistência de limites. O intervalo da `csci` foi verificado separadamente. A GPT permaneceu intacta. Se houver qualquer dúvida sobre a região de destino, pare antes de gravar.

### 5. Preserve a configuração e confirme que está zerada

1. Em **Readback**, selecione `EMMC_USER`, informe o início e o comprimento calculados para a `csci` e salve a leitura como `csci_antes.bin`. Faça uma segunda leitura independente e salve como `csci_conferencia.bin`.
2. Preserve uma cópia em separado. Guarde também as duas GPTs, as regiões físicas de inicialização e os dados necessários à recuperação. No ensaio, as regiões `EMMC_BOOT_1` e `EMMC_BOOT_2` tinham 4 MiB cada. Essas duas áreas têm endereçamento próprio. O destino da correção fica em `EMMC_USER`.
3. Abra o PowerShell na pasta com as duas leituras e confira os arquivos locais. O trecho abaixo verifica o tamanho, confirma que as leituras são iguais pelo SHA-256 e procura um byte diferente de zero em toda a primeira leitura.

```powershell
$a = Get-Item -LiteralPath '.\csci_antes.bin' -ErrorAction Stop
$b = Get-Item -LiteralPath '.\csci_conferencia.bin' -ErrorAction Stop
if ($a.Length -ne 1048576 -or $b.Length -ne 1048576) {
    throw 'O tamanho diverge do caso documentado.'
}
$hashA = (Get-FileHash -LiteralPath $a.FullName -Algorithm SHA256).Hash
$hashB = (Get-FileHash -LiteralPath $b.FullName -Algorithm SHA256).Hash
if ($hashA -ne $hashB) { throw 'As leituras divergiram.' }
$bytes = [System.IO.File]::ReadAllBytes($a.FullName)
foreach ($byte in $bytes) {
    if ($byte -ne 0) { throw 'A partição contém dados. Preserve a cópia e pare.' }
}
$hashA
```

Para uma imagem de 1 MiB completamente zerada, o SHA-256 esperado é `30e14955ebf1352266dc2ff8067e68104607e750abb9d3b36582b8af909fcb58`. Se houver qualquer conteúdo, preserve-o e interrompa este roteiro. Mesmo uma área vazia exige conferir a posição, o painel e a integridade do restante do sistema.

### 6. Confirme o painel e o suporte no carregador de inicialização

Em **Readback**, leia a partição do carregador ativo usando os limites da GPT. Nesta unidade, a partição era `lk_a`. Em um visualizador de binários, procure a sequência ASCII `p21wx` e confira o nome completo do driver. A ocorrência encontrada aqui foi `m867y_jd9365da_jl_m80n013p21wx_wxga`.

Compare o nome com a marcação física da tela ou com documentação da peça. O carregador desta unidade continha várias opções. A presença de uma delas no arquivo, isoladamente, não identifica a tela instalada. Se o código estiver ilegível ou houver mais de uma opção plausível, preserve o backup e procure confirmação técnica.

### 7. Valide a imagem de reparo no computador

No PowerShell, abra a pasta do projeto e confira o tamanho e o SHA-256 do arquivo. Os comandos abaixo apenas leem arquivos locais.

```powershell
$imagem = '.\csci_minima.bin'
(Get-Item -LiteralPath $imagem).Length
(Get-FileHash -LiteralPath $imagem -Algorithm SHA256).Hash.ToLowerInvariant()
```

O tamanho esperado é `1048576` e o SHA-256 é `ac4a738f0985159dd11c34c44cfe69eb44c7e68a7f94ac1292d28c2fcdd215f1`. Se algum valor divergir, descarte essa cópia e confira o [manifesto de integridade](SHA256SUMS.txt).

### 8. Grave exclusivamente a csci confirmada

Com o backup verificado e alimentação estável, o técnico selecionou a função *Write Memory* do SP Flash Tool, a região de usuário da eMMC e somente a imagem binária da `csci`. Conferiu o início e o comprimento em bytes com a leitura anterior. Não houve formatação, troca de conjunto de boot, atualização completa nem gravação da GPT, das regiões BOOT1 e BOOT2 ou do Android.

Antes de iniciar **Write Memory**, compare os campos da sessão com a leitura que produziu o backup. A tabela documenta os parâmetros do ensaio e o que cada campo representa.

| Campo da operação | O que conferir |
| --- | --- |
| `input-mode` | `FromFile`, com somente `csci_minima.bin` extraído do pacote |
| Região de armazenamento | `EMMC_USER`. No XML desta versão, correspondeu a `part-id="8"` |
| `addr-mode` | `PhysicalAddress`, endereço em bytes relativo ao início da região de usuário |
| `address` | Primeiro byte de `csci` calculado na etapa 4 |
| `input-length` | Tamanho exato da partição, igual ao tamanho do arquivo |
| `program-mode` | `PageOnly` |
| `is_by_sram` | `false` |

1. Com o cabo fora, confira o nome do arquivo, a região e os limites pela última vez. O arquivo de texto e o ZIP não são imagens graváveis. Se a ferramenta exigir formatação ou a inclusão de outras imagens, interrompa a operação.
2. Inicie a operação seletiva e conecte o tablet desligado da mesma forma que funcionou nas leituras. Durante a transferência, não mova o cabo nem interrompa a alimentação.
3. Aguarde o término da sessão. No ensaio, a ferramenta confirmou `1048576 / 1048576` bytes, `STATUS_OK` e código de saída zero. Uma barra em 100% por si só não confirma o conteúdo da memória.

Se a versão disponível não oferecer a operação seletiva com todos os parâmetros necessários, não a substitua por uma opção de atualização ou formatação.

### 9. Releia e teste

Após a ferramenta concluir a operação, reconecte o aparelho para uma leitura independente da mesma região. Salve a nova leitura em outro arquivo, preservando a cópia anterior. Se o nome escolhido for `csci_relida.bin`, compare os dois arquivos no computador.

```powershell
$original = Get-FileHash -LiteralPath '.\csci_minima.bin' -Algorithm SHA256
$relida = Get-FileHash -LiteralPath '.\csci_relida.bin' -Algorithm SHA256
$original.Hash -eq $relida.Hash
```

O resultado esperado é `True`. Neste reparo, a releitura também coincidiu byte por byte. A GPT primária e os primeiros 256 KiB de BOOT1, onde estava o preloader, permaneceram iguais às cópias anteriores.

Teste a partida, a imagem, o brilho e o toque em toda a tela. Confira Wi-Fi, áudio e câmeras. Reinicie uma vez para confirmar que o resultado persiste. Se a tela continuar apagada, guarde os novos registros e reavalie o diagnóstico. Uma leitura idêntica confirma a gravação, mas não garante que o painel escolhido seja adequado. Evite repetir a gravação às cegas ou experimentar imagens de outras revisões.

### 10. Interprete falhas e decida se é necessário voltar ao backup

| Sintoma ou mensagem | Próxima verificação |
| --- | --- |
| Nenhuma porta MediaTek aparece | Teste um cabo de dados conhecido e outra porta USB direta. Verifique a alimentação. Sem detecção, a etapa de gravação não se aplica. |
| O PreLoader aparece e some | Deixe a leitura preparada antes de conectar o cabo e confirme a porta atual. Uma interrupção no meio da leitura pede investigação. |
| `STATUS_SCATTER_HW_CHIP_ID_MISMATCH` | Confira a plataforma e a descrição carregada. No ensaio, o campo de plataforma estava vazio na primeira tentativa. |
| `STATUS_PRELOADER_INVALID` | No ensaio, a sessão BootROM solicitou um arquivo de inicialização ausente. A leitura pelo PreLoader da própria unidade funcionou. A mensagem sozinha não comprova defeito do preloader. |
| Releitura com tamanho ou hash diferente | Pare, confirme a região e repita apenas a leitura para avaliar a estabilidade. Não formate a eMMC. |
| Releitura correta, mas a tela continua preta | Revise a identificação do painel e os registros de partida. Um defeito da tela ou outra falha de boot exige diagnóstico próprio. |

**Retorno ao estado anterior.** Se a intervenção provocar uma regressão e houver comunicação confiável, o técnico deve confirmar a identidade da unidade, conferir o SHA-256 do backup original e reler os limites da GPT. Só então pode restaurar exclusivamente `csci_antes.bin` na mesma região da mesma unidade pelo procedimento seletivo da etapa 8. Na etapa 9, compare a releitura com o backup original. Um backup zerado devolve a condição anterior de falha. Não serve para corrigir outro aparelho. Se o tablet voltou a funcionar, conserve a cópia e encerre a intervenção.

## Como usar os arquivos do pacote

Comece pelo ZIP de reparo. Extraia tudo para uma pasta nova. O arquivo `csci_minima.bin` é o único conteúdo desse pacote que foi gravado no tablet do relato. Os scripts opcionais processam arquivos locais. Nenhum deles se comunica com a porta USB. O programa de manutenção, o driver e o Download Agent não estão incluídos.

| Arquivo | Para que serve |
| --- | --- |
| `MT6765_Android_scatter.txt` | Descrição mínima usada no diagnóstico. As duas entradas estão desabilitadas. Não contém o mapa da sua unidade. |
| `conferir_gpt.py` | Compara duas leituras da tabela de partições e mostra a posição observada da `csci`. |
| `Conferir-Reparo.ps1` | Verifica o arquivo do projeto, as duas leituras anteriores e a releitura posterior. |
| `reconstruir_csci.py` | Gera no PC uma cópia exata da imagem do reparo a partir do texto publicado. |

**Etapa 3 · Conferência da tabela.** Com Python 3.9 ou superior, abra a pasta do pacote no terminal. Substitua os caminhos pelos das suas leituras e o número pela capacidade **medida em bytes** da sua região `EMMC_USER`. O exemplo mostra o valor da unidade de referência.

```powershell
python .\conferir_gpt.py .\gpt_principal.bin .\gpt_reserva.bin --capacidade 31268536320
```

São aceitos trechos de até 2 MiB cada, com setores de 512 bytes, desde o primeiro byte e até o último setor da região, respectivamente. O código de saída 0 indica que o mapa passou nos testes. O código 1 indica uma inconsistência que exige avaliação técnica. O código 2 indica divergência ou erro de leitura. Na unidade estudada, a entrada invertida de `flashinfo` gerou o aviso 1. O programa não corrige a GPT. Não prossiga com uma dúvida sobre os limites.

**Etapas 5, 7 e 9 · Conferência dos arquivos.** No PowerShell, rode o primeiro comando para conferir a imagem. O segundo requer duas leituras independentes da configuração anterior. O último só se aplica após uma releitura posterior ao reparo. Ajuste os caminhos para as suas cópias. Se o Windows bloquear o script, use os comandos manuais dessas etapas do tutorial. Não é preciso alterar a política do Windows.

```powershell
.\Conferir-Reparo.ps1
.\Conferir-Reparo.ps1 -Antes .\csci_antes.bin -SegundaLeitura .\csci_conferencia.bin
.\Conferir-Reparo.ps1 -Depois .\csci_relida.bin
```

**Para reproduzir a imagem no computador.** O comando a seguir é opcional. Ele exige o arquivo `csci_minima.txt` original ao lado do script. O programa compara seu SHA-256, completa os 150 bytes com zeros e cria `csci_reconstruida.bin` em uma pasta que ainda não tenha um arquivo com esse nome. Confira o resultado com o hash da etapa 7. Nenhum tablet é necessário.

```powershell
python .\reconstruir_csci.py
(Get-FileHash .\csci_reconstruida.bin -Algorithm SHA256).Hash
```

## O que se sabe sobre a ROM

A instalação que voltou a iniciar já estava na memória. O reparo acrescentou a configuração do painel. A restauração de uma memória apagada exigiria validar o mapa de partições, a inicialização, a compatibilidade de cada componente e a configuração específica da unidade. Essa restauração completa não foi ensaiada.

O [relatório da versão 1.1.0](leitura-pos-reparo.md) descreve a leitura do sistema funcional e o pacote 7z. Os dois arquivos de referência da revisão B.3 abaixo pertencem à versão 1.0.0 e são independentes. Eles não são partes numeradas de um mesmo ZIP. Para estudar o conjunto, baixe ambos, confira o SHA-256 e extraia cada um em uma pasta separada, mantendo o pacote de reparo em uma terceira pasta. Assim os manifestos com o mesmo nome não se sobrescrevem.

- `ML-SO0AB-sistema-B3.zip` contém `super.bin` com as partições dinâmicas do Android 13, incluindo `system`, `product` e `vendor`. Para extraí-lo, use um descompactador com suporte a ZIP64 e um volume compatível com arquivos maiores que 4 GB. Reserve ao menos 5,7 GB adicionais.
- `ML-SO0AB-inicializacao-B3.zip` contém 14 imagens com dados, incluindo componentes de partida do conjunto A, o modem e a leitura da região BOOT1. O arquivo `preloader.bin` é uma leitura bruta dessa região. Não o selecione como atualização de outro tablet.

Para conferir os dois ZIPs antes de abrir, compare o resultado abaixo com os valores publicados na [página de downloads](https://github.com/rodrigox2000/Multilaser-M8-4G-ANS182B1-Recovery/releases/tag/v1.0.0).

```powershell
Get-FileHash .\ML-SO0AB-sistema-B3.zip -Algorithm SHA256
Get-FileHash .\ML-SO0AB-inicializacao-B3.zip -Algorithm SHA256
```

Em cada pasta extraída há um `LEIA-ME.txt` e um `SHA256SUMS.txt` próprio. O manifesto indica o SHA-256 esperado para cada imagem. Para conferir uma delas, use por exemplo `Get-FileHash .\super.bin -Algorithm SHA256`. Uma divergência exige descartar a cópia e conferir o download.

Os arquivos de referência não incluem as tabelas da unidade, calibração individual, dados de usuário nem uma seleção automática de gravação. Não concatene as imagens, não formate o dispositivo para instalá-las e não use o arquivo de diagnóstico como instalador. Para o sintoma deste relato, siga somente as etapas de diagnóstico e reparo da `csci`.


## Como relatar outro caso

Informe o modelo, a revisão da placa, a marcação do painel, o tipo de memória, o estado inicial da `csci` e o resultado do teste. Deixe de fora números de série, IMEI, fotos de etiquetas completas, cópias da memória e registros brutos do aparelho.


## Fontes e contexto

- [Discussão sobre o ML-SO0AB com a placa B.1](https://www.reddit.com/r/AssistenciaTecnica/comments/1wxu84r/procuro_romdump_original_do_multilaser_m8_4g/). A identificação da memória nesta unidade foi confirmada por leitura independente.
- [Relato da comunidade sobre a placa B.3](https://www.reddit.com/r/AssistenciaTecnica/comments/1vy11xz/resolvido_hard_brick_no_multilaser_m8_4g_mlso0ab/). Serviu para comparar as imagens e identificar alternativas de tela. O painel padrão do arquivo B.3 era diferente do que funcionou aqui. Não use uma formatação completa como etapa deste reparo.
- [Catálogo do M8 4G no Multilaser Sync](https://multilasersync.com.br/tablet-m8-4g.html). Consulte a revisão antes de escolher qualquer software do fabricante.
- [Android Verified Boot](https://android.googlesource.com/platform/external/avb/+/refs/heads/main/README.md) e [estrutura da GPT](https://uefi.org/specs/UEFI/2.11/05_GUID_Partition_Table_Format.html). Referências técnicas para integridade de imagens e limites das partições.

[Voltar ao projeto](README.md)
