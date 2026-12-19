<#
.SYNOPSIS
Confere a CSCI do reparo ML-SO0AB, placa ANS182B.1 com tela P21WX.
.DESCRIPTION
Somente leitura de arquivos locais. Não se conecta ao tablet nem grava partições.
A comparação não identifica a placa, o painel ou o endereço correto da partição.
Use cópias feitas em leituras independentes. Não duplique um arquivo para simular outra leitura.
.PARAMETER Imagem
Imagem de referência. O padrão é csci_minima.bin ao lado deste script.
.PARAMETER Antes
Primeira leitura da partição csci antes do reparo. Espera-se 1 MiB zerado.
.PARAMETER SegundaLeitura
Segunda leitura independente antes do reparo. Requer -Antes.
.PARAMETER Depois
Leitura da mesma partição após o reparo. Deve coincidir com a imagem de referência.
.EXAMPLE
.\Conferir-Reparo.ps1
.EXAMPLE
.\Conferir-Reparo.ps1 -Antes .\antes1.bin -SegundaLeitura .\antes2.bin
.EXAMPLE
.\Conferir-Reparo.ps1 -Depois .\depois.bin
.NOTES
Código de saída 0 se todos os testes solicitados passaram ou 1 se houve erro.
#>
[CmdletBinding()]
param(
    [string]$Imagem = (Join-Path -Path $PSScriptRoot -ChildPath 'csci_minima.bin'),
    [string]$Antes,
    [string]$SegundaLeitura,
    [string]$Depois
)

$ErrorActionPreference = 'Stop'
$tamanho = 1048576
$shaEsperado = 'ac4a738f0985159dd11c34c44cfe69eb44c7e68a7f94ac1292d28c2fcdd215f1'
$comparador = [System.Collections.StructuralComparisons]::StructuralEqualityComparer
$arquivosUsados = @{}

function Read-CsciLocal {
    param([string]$Origem, [string]$Etapa)
    if ([string]::IsNullOrWhiteSpace($Origem) -or $Origem -match '^[\\/]{2}|::') {
        throw "Informe um arquivo local para $Etapa."
    }
    $caminho = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Origem)
    if ($caminho -notmatch '^[a-z]:\\[^:]+$' -or
        $caminho -match '\\(CON|PRN|AUX|NUL|COM[0-9]|LPT[0-9])([.\\]|$)') {
        throw "Use um caminho de arquivo local para $Etapa."
    }
    $unidade = [System.IO.DriveInfo]::new([System.IO.Path]::GetPathRoot($caminho))
    if ($unidade.DriveType -eq [System.IO.DriveType]::Network) {
        throw "Copie o arquivo de $Etapa para uma unidade local."
    }
    if (-not [System.IO.File]::Exists($caminho)) {
        throw "Arquivo ausente ou inacessível para $Etapa ($Origem)."
    }
    if ($arquivosUsados.ContainsKey($caminho)) {
        throw "O mesmo arquivo foi indicado para $Etapa e $($arquivosUsados[$caminho]). Use leituras independentes."
    }
    $arquivosUsados[$caminho] = $Etapa
    $fluxo = [System.IO.File]::OpenRead($caminho)
    try {
        if ($fluxo.Length -ne $tamanho) {
            throw "Tamanho incorreto em $Etapa. Foram encontrados $($fluxo.Length) bytes e são necessários $tamanho."
        }
        $leitor = [System.IO.BinaryReader]::new($fluxo)
        try {
            $bytes = $leitor.ReadBytes($tamanho)
            if ($bytes.Length -ne $tamanho) { throw "Leitura incompleta em $Etapa." }
            return ,$bytes
        } finally {
            $leitor.Dispose()
        }
    } finally {
        $fluxo.Dispose()
    }
}

Write-Output 'Conferência local da CSCI para o ML-SO0AB com tela P21WX.'
Write-Output 'Este teste não grava dados nem valida o hardware ou a compatibilidade do tablet.'
try {
    $temAntes = $PSBoundParameters.ContainsKey('Antes')
    $temSegunda = $PSBoundParameters.ContainsKey('SegundaLeitura')
    if ($temSegunda -and -not $temAntes) {
        throw 'Informe também -Antes para comparar as duas leituras anteriores.'
    }

    $referencia = Read-CsciLocal $Imagem 'imagem de referência'
    $sha = [System.Security.Cryptography.SHA256]::Create()
    try {
        $hash = [BitConverter]::ToString($sha.ComputeHash($referencia)).Replace('-', '').ToLowerInvariant()
    } finally {
        $sha.Dispose()
    }
    if ($hash -cne $shaEsperado) {
        throw "A imagem difere da usada no reparo. SHA-256 obtido $hash. Esperado $shaEsperado."
    }
    Write-Output "OK  Imagem de $tamanho bytes com SHA-256 $hash"

    if ($temAntes) {
        $primeira = Read-CsciLocal $Antes 'primeira leitura anterior'
        $zeros = [byte[]]::new($tamanho)
        if (-not $comparador.Equals($primeira, $zeros)) {
            throw 'A primeira leitura contém dados. Preserve a configuração existente e não a sobrescreva.'
        }
        Write-Output 'OK  Primeira leitura inteiramente zerada.'
        if ($temSegunda) {
            $segunda = Read-CsciLocal $SegundaLeitura 'segunda leitura anterior'
            if (-not $comparador.Equals($segunda, $primeira)) {
                throw 'As leituras anteriores divergem. A segunda contém dados. Interrompa a intervenção.'
            }
            Write-Output 'OK  As duas leituras anteriores estão zeradas e coincidem byte por byte.'
        } else {
            Write-Warning 'Apenas uma leitura anterior foi fornecida. Falta uma segunda leitura independente.'
        }
    }
    if ($PSBoundParameters.ContainsKey('Depois')) {
        $posterior = Read-CsciLocal $Depois 'leitura após o reparo'
        if (-not $comparador.Equals($posterior, $referencia)) {
            throw 'A leitura após o reparo difere da imagem de referência. Não repita a gravação automaticamente.'
        }
        Write-Output 'OK  A leitura após o reparo coincide com a imagem de referência byte por byte.'
    }
    Write-Output 'Todas as verificações solicitadas passaram. O resultado se limita aos arquivos fornecidos.'
    exit 0
} catch {
    [Console]::Error.WriteLine("ERRO  $($_.Exception.Message)")
    exit 1
}
