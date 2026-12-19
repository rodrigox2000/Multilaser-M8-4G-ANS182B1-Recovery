# Leitura após o reparo · ANS182B.1 · P21WX-M30

[Projeto](README.md) · [Firmware pós-reparo · 7z · 1,65 GB](https://github.com/rodrigox2000/Multilaser-M8-4G-ANS182B1-Recovery/releases/download/v1.1.0/ML-SO0AB-ANS182B1-P21WX-Android13-v1.1.0.7z) · [Tutorial em dez etapas](https://rodrigox2000.github.io/Multilaser-M8-4G-ANS182B1-Recovery/#guia)

O proprietário confirmou o funcionamento do Android 13 após o reparo. Em 19/12/2026 o aparelho foi desligado e conectado ao USB, com a bateria instalada. A ferramenta foi configurada exclusivamente para leitura. A sessão terminou com código de saída 0, sem alterações de partições.

## O que conferimos

- O plano previa 55 arquivos de leitura e 6.210.781.184 bytes. Todos tinham o tamanho esperado. Os 21 trechos consecutivos de `super` formaram uma única imagem de 5.637.144.576 bytes.
- As duas tabelas GPT passaram na conferência dos CRCs e coincidiram nas 49 entradas. O intervalo invertido de `flashinfo` permaneceu nas duas cópias. As tabelas não foram alteradas nem incluídas no pacote.
- As 15 imagens de referência coincidiram em tamanho e SHA-256 com os arquivos da versão 1.0.0. BOOT1 e BOOT2 eram idênticas. Apenas uma cópia ficou no diretório de referência.
- A imagem `firmware/csci.bin` coincidiu com a correção `csci_minima.bin`. O hash é `ac4a738f0985159dd11c34c44cfe69eb44c7e68a7f94ac1292d28c2fcdd215f1`.
- As imagens de inicialização lidas do conjunto B, `init_boot_a` e `vendor_boot_a` estavam zeradas. Foram excluídas. As partições de dados de usuário e de calibração individual ficaram fora do plano.

## Como ler o pacote

Extraia o arquivo 7z em uma pasta nova, com pelo menos 6 GB livres após o download. Use NTFS ou exFAT no Windows, pois a partição `super` excede o limite de um arquivo em FAT32. O arquivo `INVENTARIO.csv` permite comparar tamanhos, regiões e SHA-256. O diretório `guia` contém o tutorial e o pacote de reparo da primeira versão.

```powershell
Get-FileHash -LiteralPath '.\ML-SO0AB-ANS182B1-P21WX-Android13-v1.1.0.7z' -Algorithm SHA256
```

Compare o valor com `d4b744407674044d1c777f28c59c3562772b415189b87fdc8b00dbf75a53e192` antes de extrair. Na pasta extraída, confira todos os arquivos do manifesto com o PowerShell.

```powershell
foreach ($linha in Get-Content -LiteralPath '.\SHA256SUMS.txt') {
    if ($linha -notmatch '^([0-9a-f]{64})  ([a-zA-Z0-9_./-]+)$') { throw 'Linha inválida' }
    $esperado = $Matches[1]
    $arquivo = $Matches[2]
    if ($arquivo.StartsWith('/') -or $arquivo.Contains('..')) { throw 'Caminho inválido' }
    $obtido = Get-FileHash -LiteralPath $arquivo -Algorithm SHA256 -ErrorAction Stop
    if ($obtido.Hash -ne $esperado) { throw "Divergência em $arquivo" }
    Write-Output "OK  $arquivo"
}
```

## Limites e compatibilidade

A identificação de placa, a leitura da marcação do painel e os testes de funcionamento foram realizados pelo proprietário. O resultado vale para esta unidade. A versão do Android encontrada foi `SO0AB_GOV.V2_20260206`.

A recuperação observada exigiu gravar somente a `csci`. O conjunto não foi instalado em uma memória apagada. O arquivo `firmware/MT6765_Android_scatter.txt` é um mapa parcial com todas as gravações desativadas. A imagem bruta de BOOT1 não está associada ao scatter. Os endereços registrados servem para documentar a leitura desta placa. Eles não substituem a medição da unidade em reparo.

Não formate o dispositivo nem grave todas as partições para reproduzir o reparo. Em caso de dúvida, preserve a cópia local e procure uma assistência técnica.
