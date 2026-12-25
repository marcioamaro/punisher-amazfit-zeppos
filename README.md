# Punisher Skull

Watchface digital inspirada no emblema do Justiceiro, feita para Zepp OS. O projeto tem layout para Amazfit Active 2 Round, Amazfit Bip 6 e Amazfit Bip 6 Max.

## Prévia

| Tela ativa | AOD |
| --- | --- |
| ![Prévia da tela ativa](assets/active2-round/preview.png) | ![Prévia do AOD](assets/active2-round/aod-preview.png) |

No AOD, a composição e o relógio mantêm a posição e o tamanho da tela ativa. Só o fundo muda para a arte mais limpa e os dígitos passam para cinza escuro.

## Compatibilidade

| Alvo do projeto | Relógios | Resolução de referência |
| --- | --- | --- |
| `active2-round` | Amazfit Active 2 Round | 466 × 466 px |
| `bip6-square` | Amazfit Bip 6 | 390 × 450 px |
| `bip6-max-square` | Amazfit Bip Max | 480 × 480 px |

A hora é desenhada por um widget `IMG_TIME` e vem do relógio do dispositivo. Os PNGs dos algarismos são apenas a aparência dos números; eles não representam um horário fixo.

## O que é necessário

- Windows 10/11, macOS ou Linux para compilar.
- Node.js 22 ou superior. Instale uma versão LTS compatível com o Zeus CLI.
- npm, instalado junto com o Node.js.
- Para instalar no relógio: app Zepp no telefone, relógio emparelhado e telefone conectado à mesma rede local do computador durante a prévia local.

**Não é necessário ter conta no Zepp Developer Center para compilar (`zeus build`) nem para usar a prévia local (`zeus preview --local`).** A instalação no relógio ainda usa o app Zepp e uma conta Zepp normal para emparelhar o dispositivo. O modo de desenvolvedor é ativado dentro desse app.

O comando `zeus preview` sem `--local` usa o serviço de prévia do Open Platform e pode pedir login de desenvolvedor. Para o fluxo descrito neste README, use sempre `--local`.

## 1. Instalar o Node.js

Baixe uma versão LTS compatível com Node.js 22 ou superior em [nodejs.org](https://nodejs.org/). No Windows, use o instalador `.msi` e mantenha as opções padrão, incluindo a instalação do npm.

Feche e abra novamente o PowerShell e confira as versões:

```powershell
node --version
npm --version
```

O primeiro comando precisa mostrar `v22` ou superior.

## 2. Instalar o Zeus CLI

No PowerShell, instale o CLI globalmente:

```powershell
npm install --global @zeppos/zeus-cli
```

Confira a instalação:

```powershell
zeus --version
```

Para usar `zeus preview --local`, utilize Zeus CLI 1.10.3 ou superior. Se o comando `zeus` não for encontrado logo após instalar, feche e reabra o terminal. No Windows, confirme também que a pasta global de comandos npm está no `PATH`:

```powershell
npm config get prefix
```

## 3. Baixar o projeto

Como este repositório é privado, a conta GitHub que fará o clone precisa ter acesso a ele. Com Git instalado e autenticado no GitHub, execute:

```powershell
git clone https://github.com/marcioamaro/punisher-aod-igual.git
cd punisher-aod-igual
```

Não é preciso executar `npm install` dentro do projeto para compilar: o Zeus CLI global contém as ferramentas necessárias.

## 4. Compilar localmente, sem conta de desenvolvedor

Na pasta que contém `app.json`, execute:

```powershell
zeus build
```

Esse comando compila os três alvos configurados e grava os instaláveis `.zab` em `dist/`. Ele não publica a watchface, não precisa de login do Zepp Developer Center e não gera um QR para o relógio.

Para conferir os arquivos gerados:

```powershell
Get-ChildItem .\dist\*.zab
```

O conteúdo de `dist/` é gerado pelo build e não é versionado neste repositório. Rode `zeus build` novamente sempre que quiser gerar um pacote novo.

## 5. Ativar o modo desenvolvedor no app Zepp

Faça isso uma vez no telefone:

1. Abra o app **Zepp** e entre na conta que já está emparelhada com o relógio.
2. Abra **Perfil → Configurações → Sobre**. Dependendo da versão do app, a tela pode aparecer como **Perfil → Configurações → Sobre o Zepp**.
3. Toque sete vezes seguidas no ícone/logo do Zepp até aparecer a confirmação de que o modo desenvolvedor foi ativado.
4. Volte para **Perfil → Configurações** e habilite **Modo desenvolvedor**, se o app mostrar essa chave.
5. Volte à página **Perfil → Meus dispositivos**, abra o relógio emparelhado e role até o fim da página.
6. Toque em **Modo desenvolvedor**. A página deve mostrar as ferramentas de desenvolvimento e a opção de leitura de QR.

Os nomes podem variar um pouco entre versões e idiomas do app. A opção de leitura fica dentro da página de Modo desenvolvedor do dispositivo emparelhado.

## 6. Gerar e ler o QR local

Para gerar a prévia local e o QR em um único passo, entre na pasta do projeto e rode `zeus preview --local` com o alvo do seu relógio. **Não precisa rodar `zeus build` antes**: o comando de preview compila o alvo escolhido, inicia um servidor HTTP temporário no computador e mostra o QR no terminal. O QR aponta para esse servidor local, não para um pacote publicado no Open Platform.

O computador e o telefone precisam estar na mesma rede Wi-Fi/LAN. Deixe o terminal aberto até concluir a instalação; fechar o comando encerra o servidor e invalida aquela prévia.

O argumento `--target` recebe o nome do dispositivo reconhecido pelo Zeus. Use exatamente um destes nomes: `Amazfit Active 2 NFC (Round)`, `Amazfit Active 2 (Round)`, `Amazfit Bip 6` ou `Amazfit Bip Max`. As chaves `active2-round`, `bip6-square` e `bip6-max-square` identificam configurações do projeto, mas não são valores válidos para `--target`.

### Amazfit Active 2 Round

Na pasta do projeto:

```powershell
zeus preview --local --target "Amazfit Active 2 (Round)"
```

Para a variante NFC do Active 2, use `"Amazfit Active 2 NFC (Round)"` no lugar do nome acima.

### Amazfit Bip 6

```powershell
zeus preview --local --target "Amazfit Bip 6"
```

### Amazfit Bip 6 Max

```powershell
zeus preview --local --target "Amazfit Bip Max"
```

Se o computador tiver mais de uma conexão de rede ou o QR usar um endereço inacessível pelo telefone, descubra o IPv4 da conexão Wi-Fi com:

```powershell
ipconfig
```

Use o endereço IPv4 da placa conectada à mesma rede do telefone. Por exemplo:

Com o nome de dispositivo aceito pelo CLI, o exemplo completo fica assim:

```powershell
zeus preview --local --target "Amazfit Active 2 (Round)" --host 192.168.1.25
```

Troque `192.168.1.25` pelo endereço mostrado no seu computador. Se o Windows perguntar se o Node.js pode aceitar conexões na rede privada, permita para a rede doméstica em uso.

Quando o QR aparecer:

1. Deixe o comando rodando no PowerShell. O servidor local permanece disponível enquanto esse processo estiver aberto.
2. No telefone, abra **Zepp → Perfil → Meus dispositivos → [seu relógio] → Modo desenvolvedor**.
3. Toque em **Ler/Scan** ou no ícone de QR no topo da tela.
4. Aponte a câmera aberta pelo app Zepp para o QR exibido no monitor. Use o leitor do modo desenvolvedor; a câmera normal do telefone não inicia a instalação da watchface.
5. Confirme a instalação no app e aguarde a transferência para o relógio.
6. No relógio, selecione **Punisher Skull** na lista de mostradores, se ele ainda não for aplicado automaticamente.
7. Depois da instalação, pressione `Ctrl+C` no PowerShell para encerrar o servidor de prévia.

Se estiver lendo este README no mesmo telefone, abra o QR em outro dispositivo/tela (por exemplo, no monitor do computador) para que a câmera do app Zepp consiga enquadrá-lo.

## 7. Problemas comuns

### O comando `zeus preview --local` pede login

Confira `zeus --version`. Atualize o CLI para 1.10.3 ou mais recente:

```powershell
npm install --global @zeppos/zeus-cli@latest
```

Confirme também que o comando contém `--local`. Sem essa opção, o preview pode usar o serviço do Open Platform e pedir login.

### O QR é lido, mas o app não baixa o pacote

- Mantenha o PowerShell com `zeus preview --local` aberto.
- Conecte telefone e computador à mesma rede local; redes de convidados podem bloquear comunicação entre aparelhos.
- Desative temporariamente VPN ou proxy no telefone e no computador.
- Selecione o alvo que corresponde exatamente ao modelo do relógio.
- Para `--target`, use o nome reconhecido pelo Zeus, por exemplo `"Amazfit Bip 6"`; `active2-round` e outras chaves do `app.json` não são nomes de dispositivo aceitos nesse argumento.
- Se o servidor anunciou o endereço errado, repita o comando com `--host` e o IPv4 do computador.
- Verifique se o firewall do Windows permitiu conexões do Node.js na rede privada.

### O relógio não aparece no Modo desenvolvedor

Confirme que o relógio está emparelhado e conectado no app Zepp usado para escanear o QR. A tela de modo desenvolvedor da conta precisa abrir a página do mesmo relógio.

### Quero só criar o instalável

Use `zeus build`. Não é necessário abrir o modo desenvolvedor nem gerar QR para criar os arquivos `.zab` em `dist/`.

## Gerar novamente os PNGs

Os recursos de imagem usados pelo projeto já ficam em `assets/`. Para recriá-los a partir das fontes em `tools/`, instale Python e Pillow:

```powershell
python -m pip install --upgrade Pillow
python tools/generate_assets.py
```

Depois compile novamente:

```powershell
zeus build
```

## Estrutura principal

```text
app.json                   Manifesto, versões e alvos de dispositivo
watchface/index.js         Composição da tela ativa e do AOD
assets/active2-round/      Fundo, dígitos e prévias do Active 2 Round
assets/bip6-square/        Recursos do Bip 6
assets/bip6-max-square/    Recursos do Bip 6 Max
tools/generate_assets.py   Gerador dos fundos, dígitos e prévias
tools/                     Fontes usadas para gerar as imagens
dist/                      Pacotes .zab gerados localmente (não versionados)
```

## Links úteis

- [Documentação do Zeus CLI](https://docs.zepp.com/docs/guides/tools/cli/)
- [Modo desenvolvedor do app Zepp](https://docs.zepp.com/docs/guides/tools/zepp-app/)
- [Instalação pelo QR Code](https://docs.zepp.com/docs/guides/tools/watchface/guides/scanCode/)
- [Pacote Zeus CLI no npm](https://www.npmjs.com/package/@zeppos/zeus-cli)
