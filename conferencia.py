import os
import shutil
import time
import traceback

from playwright.sync_api import sync_playwright



# -----------------------------------------------------------------  empresas --------------------------------------------------------------
EMPRESAS = [
    "BERLIM ADM  . Baixada (01-41)",
    "BERLIM AGRO (01-34)",
    "CARMIX LOCADORA (01-91)",
    "CITROEN - FSA (01-41)",
    "CITROEN - PECAS BABITA (03-03)",
    "CITROEN - URUGUAI (02-22)",
    "CITROEN . CID INDUSTRI (05-75)",
    "CITROEN . Logistíca B. (06-56)",
    "FIAT - C.NOVA (01-74)",
    "FIAT - CONTAGEM (04-17)",
    "FIAT - FSA (03-36)",
    "FIAT - URUGUAI (06-89)",
    "FIAT . Inativa BABITA (07-60)",
    "FIAT . Inativa FREI C. (05-06)",
    "FIAT . Inativa OSÓRIO (25-41)",
    "FIAT . Logística BETIM (12-27)",
    "FIAT . Peças BABITA (14-99)",
    "FIAT BABITA LOGIST (10-65)",
    "FORD - LOURDES (04-20)",
    "FORD - MATRIZ (01-88)",
    "FORD . CONTAGEM (14-00)",
    "FORD . Depósito URUGUA (13-11)",
    "FORD . Inativa BABITA (02-69)",
    "FORD . Inativa BOTAFOG (11-50)",
    "FORD . Inativa FSA (05-01)",
    "FORD . Inativa URUGUAI (10-79)",
    "FORD . Logística BETIM (12-30)",
    "FORD . Peças BABITA (09-35)",
    "INTER BH . Baixada (01-80)",
    "INTERCON . Baixada (01-80)",
    "INTERMINAS . Baixada (01-42)",
    "INTERRIO . Baixada (01-29)",
    "JEEP - C. IND. (02-49)",
    "JEEP - C.NOVA (04-00)",
    "JEEP - LOURDES (01-68)",
    "JEEP . Logística BETIM (06-72)",
    "JEEP . Peças FSA (03-20)",
    "JEEP RAM . PEÇAS BABITA (05-91)",
    "LOCADORA BARRA MANSA (02-74)",
    "LOCADORA LOURDES (01-93)",
    "MINAS RIO (01-08)",
    "MOLINARI ADM (01-74)",
    "MULTIMARCAS Roma F P (01-62)",
    "NARDI PART (01-85)",
    "NARDI RJ . Baixada (01-99)",
    "NPS MG (01-61)",
    "NPS RJ (02-42)",
    "PEUGEOT - BOTAFOGO (03-20)",
    "PEUGEOT - C.IND. (04-01)",
    "PEUGEOT - FSA (06-73)",
    "PEUGEOT - URUGUAI (01-69)",
    "PEUGEOT . Inativa BAB. (05-92)",
    "PEUGEOT . Inativa F.CA (02-40)",
    "PEUGEOT . Logística B. (08-35)",
    "PEUGEOT . Peças BABITA (07-54)",
    "QUICK LANE - FORD CI (01-39)",
    "RENAULT - C.NOVA (02-39)",
    "RENAULT - CONTAGEM (03-10)",
    "RENAULT - NOVA IGUAÇU (01-58)",
    "RENAULT - RECREIO (08-24)",
    "RENAULT . Logística B. (07-43)",
    "RENAULT . Logística S. (06-62)",
    "RENAULT . Peças BABITA (04-09)",
    "RENAULT . Peças C.NOVA (05-81)",
    "SAN MARCO (01-38)",
    "SAN MARCO ADM RJ (02-19)",
    "TOYOTA - BARRA MANSA (01-41)",
    "TOYOTA - RESENDE (02-22)",
    "VAT PREST SERV (01-55)",
    "VAT PREST SERV (RJ) (02-36)",
    "VOLKS OFC - BOTAFOGO (02-62)",
    "VOLKSWAGEN - BOTAFOGO (01-81)",
    "YAMAHA - ABILIO MACHAD (15-09)",
    "YAMAHA - AMAZONAS (02-86)",
    "YAMAHA - BARREIRO (11-77)",
    "YAMAHA - BETIM (13-39)",
    "YAMAHA - C.NOVA (04-48)",
    "YAMAHA - CONTAGEM (09-52)",
    "YAMAHA - CONTORNO (12-58)",
    "YAMAHA - PEDRO I (01-03)",
    "YAMAHA - SANTA LUZIA (14-10)",
    "YAMAHA . Logística B. (16-81)",
    "YAMAHA . Peças BABITA (10-96)"
]

from sql_empresas import buscar_todas_empresas

empresas = buscar_todas_empresas()

if not empresas:
    print("Não tem empresas no SQL")
    EMPRESAS = EMPRESAS  # mantém a padrão
else:
    print("Tem empresas no SQL")
    EMPRESAS = empresas
# -----------------------------------------------------------------  empresas --------------------------------------------------------------

def clicar_em_frame_recursivo(page, role, name):
    def buscar_recursivo(frame_atual):
        try:
            alvo = frame_atual.get_by_role(role, name=name).first
            if alvo.count() > 0:
                alvo.click(timeout=1000)
                return True
        except:
            pass

        for filho in frame_atual.child_frames:
            if buscar_recursivo(filho):
                return True
        return False

    return buscar_recursivo(page.main_frame)

def selecionar_em_frame_click(aba_paramentro, seletor_id, mensagem_sucesso, tempo_maximo):
    try:
        aba_paramentro.get_by_role("button", name="OK").click(timeout=100)
        print("✅ OK clicado")
    except:
        time.sleep(0.1)  
    
    intervalo = 0.1     # 100ms
    tempo_passado = 0  

    while tempo_passado < tempo_maximo:
        for frame in aba_paramentro.frames:
            
            campo = frame.locator(seletor_id)

            if campo.count() > 0 and campo.first.is_visible():
                time.sleep(0.3)
                campo.first.click()
                print(f"✅ {mensagem_sucesso}")
                return True            

        time.sleep(intervalo)
        tempo_passado += intervalo

    # 🚨 AGORA SIM: lança erro de verdade
    raise Exception(f"Não foi possível realizar: {mensagem_sucesso}")     



def selecionar_em_frame_digitar(aba_paramentro, seletor_id, texto, mensagem_sucesso, tempo_maximo):
    try:
        aba_paramentro.get_by_role("button", name="OK").click(timeout=100)
        print("✅ OK clicado")
    except:
        time.sleep(0.1)  

    
    intervalo = 0.1     # 100ms
    tempo_passado = 0

    while tempo_passado < tempo_maximo:
        for frame in aba_paramentro.frames:
            
            campo = frame.locator(seletor_id)

            if campo.count() > 0 and campo.first.is_visible():
                time.sleep(0.3)
                campo.click()
                time.sleep(0.4)
                campo.first.fill(texto)
                print(f"✅ {mensagem_sucesso}")
                return True
            
        time.sleep(intervalo)
        tempo_passado += intervalo

    # 🚨 AGORA SIM: lança erro de verdade
    raise Exception(f"Não foi possível realizar: {mensagem_sucesso}")                      



def selecionar_em_frame_selecionar(aba_paramentro, seletor_id, valor_select, mensagem_sucesso, tempo_maximo):
    try:
        aba_paramentro.get_by_role("button", name="OK").click(timeout=100)
        print("✅ OK clicado")
    except:
        time.sleep(0.1)  
   
    intervalo = 0.1     # 100ms
    tempo_passado = 0

    while tempo_passado < tempo_maximo:
        for frame in aba_paramentro.frames:

            campo = frame.locator(seletor_id)

            if campo.count() > 0 and campo.first.is_visible():

                for tentativa in range(3):
                    time.sleep(0.3)

                    # Seleciona pelo value
                    campo.first.select_option(value=valor_select)

                    time.sleep(0.3)

                    # Confere se realmente selecionou
                    valor_atual = campo.first.locator("option:checked").text_content().strip()

                    if valor_atual == valor_select:
                        print(f"✅ {mensagem_sucesso}")
                        return True

                    print(f"⚠️ Tentativa {tentativa+1} falhou, tentando novamente...")

                print("❌ Não conseguiu confirmar seleção")
                return False            

        time.sleep(intervalo)
        tempo_passado += intervalo

    # 🚨 AGORA SIM: lança erro de verdade
    raise Exception(f"Não foi possível realizar: {mensagem_sucesso}") 



# --- Configurações ---
# Define um diretório temporário para o perfil do usuário
PERFIL_TEMP = os.path.join(os.getcwd(), "chrome_profile_faturamendo_de_comissao")

def limpar_perfil_antigo():
    """Tenta limpar o perfil anterior com tratamento de erro para arquivos em uso."""
    if os.path.exists(PERFIL_TEMP):
        print("🧹 Limpando perfil temporário antigo...")
        try:
            shutil.rmtree(PERFIL_TEMP, ignore_errors=True)
            print("✓ Limpeza concluída.")
        except Exception as e:
            # Em Windows, às vezes arquivos ficam travados. Ignoramos para não travar o script.
            print(f"⚠️ Aviso: Não foi possível limpar completamente a pasta (arquivos em uso?): {e}")
    
    os.makedirs(PERFIL_TEMP, exist_ok=True)

def aplicar_stealth_basico(page):
    """
    Aplica apenas as contramedidas essenciais. 
    Às vezes, tentar esconder demais (ex: spoofing de canvas) cria assinaturas únicas 
    que são mais fáceis de detectar do que um navegador limpo.
    """
    script = """
    () => {
        // 1. Remove a flag 'navigator.webdriver' (A mais crítica)
        Object.defineProperty(navigator, 'webdriver', {
            get: () => undefined,
            configurable: true 
        });

        // 2. Garante que 'chrome' runtime existe (para parecer Chrome real e não Chromium puro)
        if (!window.chrome) {
            window.chrome = {
                runtime: {}
            };
        }

        // 3. Spoofing simples de permissões para evitar 'denied' automático
        const originalQuery = navigator.permissions.query;
        navigator.permissions.query = (parameters) => (
            parameters.name === 'notifications' ?
            Promise.resolve({ state: Notification.permission }) :
            originalQuery(parameters)
        );
        
        // 4. Plugins falsos apenas se a lista estiver vazia (comum em automação)
        if (navigator.plugins.length === 0) {
            Object.defineProperty(navigator, 'plugins', {
                get: () => [1, 2, 3], // Fake length
            });
        }
    }
    """
    page.add_init_script(script)

def executar_faturamendo_de_comissao():
    print("=" * 60)
    print("🕵️  Navegador Stealth - Modo Google Chrome Real")
    print("=" * 60)

    limpar_perfil_antigo()

    # Argumentos para parecer o máximo possível com um uso "limpo" do navegador
    args = [
        '--disable-blink-features=AutomationControlled', # Desativa detecção padrão do Chrome
        '--start-maximized',       # Inicia maximizado nativamente
        '--no-default-browser-check',
        '--disable-infobars',
        '--disable-notifications',
        '--disable-popup-blocking',
        "--start-maximized",
    ]
    erro_count = 0

    while True:
         
        try:
            with sync_playwright() as p:
                print("\n🚀 Iniciando navegador...")
                import time
                import shutil
                from pathlib import Path
                
                # Tenta lançar o Chrome instalado no sistema.
                # Se der erro, remova o 'channel="chrome"' para usar o Chromium embutido.
                context = p.chromium.launch_persistent_context(
                    user_data_dir=PERFIL_TEMP,
                    channel="chrome",          # <--- PONTO CHAVE: Usa o Chrome real instalado
                    headless=False,            # Obrigatório False para logins com captcha
                    no_viewport=True,          # <--- PONTO CHAVE: Permite que o navegador defina o tamanho da janela
                    args=args,
                    ignore_default_args=["--enable-automation"], # Remove a barra "Um software de teste está controlando..."
                    accept_downloads=True,
                    # O locale deve bater com o seu IP (pt-BR para Brasil)
                    locale='pt-BR',
                    timezone_id='America/Sao_Paulo'
                )

                page = context.pages[0] if context.pages else context.new_page()
                
                # Aplica o stealth
                aplicar_stealth_basico(page)

                print("🌐 Acessando página de login...")
                
                # timeout aumentado para conexões lentas ou redirecionamentos
                '''
                try:
                    page.goto("https://sts.fiatgroup.com/adfs/ls/?wa=wsignin1.0&wtrealm=https%3a%2f%2fuprssaml.fiat.com&wctx=rm%3d0%26id%3dpassive%26ru%3d%252ffiat%252fDefault.aspx%253ftarget%253dhttps%25253A%25252F%25252Flinkentry.fiat.com%2526debug%253d0&wct=2023-02-24T18%3a15%3a08Z&whr=http%3a%2f%2fsts.fiatgroup.com%2fadfs%2fservices%2ftrust", timeout=60000, wait_until="domcontentloaded")
                except Exception as nav_err:
                    print(f"⚠️ Alerta de navegação (pode ser normal se houver redirecionamento): {nav_err}")
                    '''

                print("\n" + "=" * 60)
                print("✅ PRONTO PARA USO MANUAL")
                print("👉 O navegador está aberto usando o motor do Google Chrome.")
                print("👉 Realize o login manualmente.")
                print("👉 Para encerrar, feche a janela do navegador.")
                #print("=" * 60)

                
                #############################################################################################################  Excelll
                import pandas as pd
                
                import re

                from pathlib import Path
                import pandas as pd

                               
                pasta = Path(".")

                for arquivo_csv in pasta.glob("*.csv"):

                    try:
                        df = pd.read_csv(arquivo_csv, dtype=str, encoding="utf-8", sep=None, engine="python")
                    except:
                        df = pd.read_csv(arquivo_csv, dtype=str, encoding="latin1", sep=None, engine="python")

                    arquivo_xlsx = arquivo_csv.with_suffix(".xlsx")

                    df.to_excel(arquivo_xlsx, index=False, engine="openpyxl")

                    print(f"Convertido: {arquivo_csv.name} -> {arquivo_xlsx.name}")

                    # Exclui o CSV
                    arquivo_csv.unlink()

                    print(f"Removido: {arquivo_csv.name}")




                # 1. Localiza os arquivos
                pasta = Path(".")
                arquivos_encontrados = list(pasta.glob("*.xls*"))

                # 2. O loop 'for' para processar cada um
                print(f"Encontrados {len(arquivos_encontrados)} arquivos.\n")


                lista_usuarios = [   

                    {"login": "br-91855.d237", "senha": "Roma@2026", "Unidade": "CONTAGEM", "Marca": "FIAT"},  # 26/02
                    {"login": "br-91856.d137", "senha": "Roma@2026", "Unidade": "FSA", "Marca": "FIAT"},   # 26/02     ####  -------
                    {"login": "br-91329.d127", "senha": "Roma@2026", "Unidade": "C.NOVA", "Marca": "FIAT"},
                    {"login": "br-91858.d096", "senha": "Roma@2026", "Unidade": "URUGUAI", "Marca": "FIAT"},
                    {"login": "br-90431.d071", "senha": "Roma@2026", "Unidade": "LOURDES", "Marca": "JEEP"}, # 26/02 
                    {"login": "br-90457.d036", "senha": "Roma@2026", "Unidade": "C. IND", "Marca": "JEEP"}, # gueonani testar se deu certo
                    {"login": "br-90065.d014", "senha": "Roma@2026", "Unidade": "C.NOVA", "Marca": "JEEP"},                    
                ]

                for arquivo in arquivos_encontrados:
                    nome_do_arquivo = arquivo.name
                    print(f"\n--- Analisando arquivo: {nome_do_arquivo} ---")
                    
                    # Extrai apenas os números do nome do arquivo (ex: de '91855 13.02.26' pega '91855')
                    # O r'\d+' busca a primeira sequência de números que encontrar
                    numeros_no_nome = re.findall(r'\d+', nome_do_arquivo)
                    codigo_arquivo = "".join(numeros_no_nome) if numeros_no_nome else None

                    if not codigo_arquivo:
                        print(f"⚠️ Não foi possível encontrar um código numérico no nome do arquivo: {nome_do_arquivo}")
                        continue

                    # Carrega o arquivo atual no Pandas
                    df = pd.read_excel(arquivo)
                    print(f"Total de registros no Excel: {len(df)}")

                    cod_encontrado = False

                    # Agora percorremos os usuários para achar o que tem o código do arquivo no login
                    for usuario in lista_usuarios:
                        login = usuario["login"]
                        
                        # Verifica se o código do arquivo (ex: 91855) está dentro do login (ex: br-0091855.d237)
                        numeros_login = re.findall(r'\d+', login)
                        numeros_login = numeros_login[0] if numeros_login else ""

                        if numeros_login in codigo_arquivo:
                            senha = usuario["senha"]
                            senha = usuario["senha"]
                            unidade = usuario["Unidade"]
                            marca = usuario["Marca"]

                            cod_encontrado = True

                            print(f"📍 Usuário Correspondente: {login} (Código: {codigo_arquivo})")
                            print(f"Logando com {login} / {senha} / {unidade} / {marca}")

                            empresa_encontrada = None

                            for empresa in EMPRESAS:
                                if marca.upper() in empresa.upper() and unidade.upper() in empresa.upper():
                                    empresa_encontrada = empresa
                                    break

                            if empresa_encontrada:
                                print("✅ Empresa encontrada:", empresa_encontrada)
                                print(nome_do_arquivo)
                                # SE QUISER PROCESSAR APENAS ESSE USUÁRIO PARA ESTE ARQUIVO, USE 'break' AQUI
                            else:
                                print("❌ Empresa não encontrada na lista para este usuário")

                            #############################################################################################################  Excelll
                            arquivo_excel = nome_do_arquivo
                            xls = pd.ExcelFile(arquivo_excel)   # agora sim vira um objeto ExcelFile
                            aba = xls.sheet_names[0]

                            # Lê a planilha
                            df = pd.read_excel(arquivo_excel, sheet_name=aba, dtype=str)
                
                            ###############################################################################   Filtros

                            # Garante que as colunas existem no DataFrame
                            for coluna in ["ERRO_FATURAMENTO DE COMIÇÃO", "baixado"]:
                                if coluna not in df.columns:
                                    df[coluna] = ""   # cria a coluna vazia
                                # Salva de volta no Excel
                            with pd.ExcelWriter(arquivo_excel, engine="openpyxl", mode="a", if_sheet_exists="overlay") as writer:
                                df.to_excel(writer, sheet_name=aba, index=False, startrow=0)

                            time.sleep(0.1)

                            # Lê a planilha
                            df = pd.read_excel(arquivo_excel, sheet_name=aba, dtype=str)
                            
                            tem_linha_vazia = False

                            for idx, row in df.iterrows():
                                # Se o erro é nulo E a mensagem é nula, a linha está livre
                                if pd.isna(row["ERRO_FATURAMENTO DE COMIÇÃO"]) and pd.isna(row["baixado"]):
                                    tem_linha_vazia = True
                                    print(f"➡️ Linha {idx} está disponível (vazia) para processamento.")
                                    break


                            # Resultado final
                            if not tem_linha_vazia:
                                print("🛑 Todas as linhas já possuem ERRO ou DATA ou STATUS bloqueado — STOP.\nFim ...")

                                # ✅ Fecha a conexão com o pandas ANTES de mexer no arquivo                                 
                                xls.close()
                                time.sleep(0.2)                                 

                                caminho = Path(arquivo_excel)

                                # Verifica se já está concluído
                                if "Concluido" in caminho.stem:
                                    print("⚠️ Arquivo já está marcado como Concluido. Nada foi feito.")
                                else:

                                    novo_nome = caminho.parent / f"{caminho.stem} - Concluido{caminho.suffix}"

                                    shutil.copy2(caminho, novo_nome)
                                    caminho.unlink()

                                    print("✅ Arquivo finalizado:", novo_nome.name)                        
                
                                continue

                            else:
                                print("✔ Existe linha para processar — continuar.")
                            ''''''
                            ###############################################################################   Filtros                   
                        
                            # ------------------------------   SEGUNDA ETAPA - Cancelado ------------------------------------

                            ### --------------------------

                            nova_aba = page.context.new_page()
                            nova_aba.goto("https://dealernetroma.com.br/LoginAux.aspx?Windows")

                            ussuario = "FATFIATFSA"
                            def logar():
                                nova_aba.locator("#vUSUARIO_IDENTIFICADORALTERNATIVO").click()
                                nova_aba.wait_for_timeout(100)                                
                                nova_aba.locator("#vUSUARIO_IDENTIFICADORALTERNATIVO").fill(ussuario)
                                nova_aba.wait_for_timeout(200)
                                nova_aba.locator("#vUSUARIOSENHA_SENHA").click()
                                nova_aba.wait_for_timeout(100)
                                nova_aba.locator("#vUSUARIOSENHA_SENHA").fill("V3ra!7gL$pQw2zXs")
                                nova_aba.wait_for_timeout(200)
                                nova_aba.get_by_role("button", name="Submit").click()
                                nova_aba.wait_for_timeout(500)

                            ######---------------- Filtro --------------------------------- 

                            alvo = empresa_encontrada


                            def selecionar_filtro():
                                primeira_palavra = alvo.split()[0]
                                print(primeira_palavra)

                                lista_fiat = EMPRESAS  
                                botao_alvo = nova_aba.get_by_role("button", name=alvo)

                                # ==============================
                                # 1️⃣ Se já estiver clicável → não faz nada
                                # ==============================
                                if botao_alvo.count() > 0 and botao_alvo.is_enabled():
                                    print("✅ Alvo já está disponível. Nada a fazer.")
                                else:
                                    print("🔄 Alvo não disponível. Tentando ativar via FIAT...")

                                    # ==============================
                                    # 2️⃣ Clicar em alguma FIAT disponível
                                    # ==============================
                                    fiat_clicada = False
                                    for nome in lista_fiat:
                                        try:
                                            # Diminuí um pouco o timeout para ser mais rápido na busca
                                            nova_aba.locator(f"text={nome}").first.wait_for(timeout=200)
                                            nova_aba.locator(f"text={nome}").first.click(force=True)
                                            print("➡ Clicado:", nome)
                                            fiat_clicada = True
                                            break
                                        except:
                                            continue

                                    # ==============================
                                    # 3️⃣ Hover e clique no Alvo
                                    # ==============================
                                    if fiat_clicada:
                                        nova_aba.wait_for_timeout(500)
                                        nova_aba.get_by_role("link", name=primeira_palavra, exact=True).hover()
                                        nova_aba.wait_for_timeout(500)

                                        try:
                                            # Tenta clicar no alvo final
                                            alvo_final = nova_aba.locator(f"text={alvo}").first
                                            alvo_final.wait_for(timeout=3000)
                                            alvo_final.click(force=True)
                                            print("➡ Clicado no alvo final:", alvo)
                                        except:
                                            print(f"❌ Falha ao tentar clicar no texto {alvo}")
                            


                            def executar_teste():
                                erros = 1       #  Altere
                                tentativas = 15     #  Altere

                                while True:
                                    try:
                                        print(f"Tentativa {erros}/{tentativas}")

                                        if erros >= tentativas:          #  Altere para testar
                                            break

                                        # Coddd  se der erro aqui volta
                                        logar()

                                        selecionar_filtro()
                                        
                                        #------------------------- número máximo de licenças ------------------------------------
                                        def verificar_limite_recursivo(frame_atual): 
                                            try:
                                                # 🔎 Procura pelo texto diretamente no frame atual
                                                if frame_atual.locator("text=número máximo de licenças").count() > 0:
                                                    print("⚠️ Limite de licenças detectado!")
                                                    return True
                
                                            except:
                                                pass
                
                                            # 🔎 Procurar nos frames filhos (recursivo) (Tree Traversal)
                                            for filho in frame_atual.child_frames:
                                                if verificar_limite_recursivo(filho):
                                                    return True
                
                                            return False

                                        time.sleep(2)
                
                                        if verificar_limite_recursivo(nova_aba.main_frame):
                                            print("⛔ Pulando execução por excesso de usuários.")
                                            nova_aba.wait_for_timeout(500)
                                            nova_aba.get_by_role("button", name=(ussuario)).click()
                                            nova_aba.wait_for_timeout(500)
                                            nova_aba.locator("a:has-text('Logout')").click()
                                            nova_aba.wait_for_timeout(500)
                                            raise Exception("Erro induzido")
                                            # Coddd  se der erro aqui volta                                             

                                        #------------------------- número máximo de licenças ------------------------------------

                                        print("✅ Execução bem-sucedida")
                                        break  #  SAI DA FUNÇÃO SE DER CERTO

                                    except Exception as e:
                                        print(f"⚠️ Erro: {e}")
                                        print("🔄 Reiniciando do zero...")

                                        erros += 1

                                        time.sleep(60)  # evita loop agressivo


                            executar_teste()
                            print("🏁 Continua o script normalmente")


                            # ==========================================================
                            # 5️⃣ VALIDAÇÃO FINAL (FORA DA DEF)
                            # ==========================================================

                            # IMPORTANTE: Redefinimos o locator aqui para garantir que ele 
                            # não esteja "obsoleto" (stale) se a página atualizou
                            botao_alvo = nova_aba.get_by_role("button", name=alvo)

                            nova_aba.wait_for_timeout(1000) # Aguarda renderização final

                            # Verificamos se o botão do alvo existe e está visível
                            if botao_alvo.count() == 0 or not botao_alvo.is_visible():
                                print("⚠️ ERRO CRÍTICO: O alvo não está visível. Tentando recuperar...")
                                
                                # Chama a função de reparo que você já tem
                                selecionar_filtro() 
                                
                                # Re-validação após tentar consertar
                                nova_aba.wait_for_timeout(1500)
                                # Atualiza o localizador novamente após o reparo
                                botao_alvo = nova_aba.get_by_role("button", name=alvo)
                                
                                if botao_alvo.count() == 0 or not botao_alvo.is_visible():
                                    print("❌ FALHA DEFINITIVA: Alvo não encontrado após tentativa de reparo.")
                                    raise Exception(f"Erro induzido: Não foi possível selecionar o filtro {alvo}")
                                else:
                                    print(f"✅ Reparo concluído com sucesso para: {alvo}")
                            else:
                                print(f"✨ Sucesso: {alvo} já estava confirmado.")
                                                            



                            # ----------------  CABEÇARIO ----------------------
                            #nova_aba.wait_for_timeout(600) ;           nova_aba.get_by_text("Produtos", exact=True).click()
                            #nova_aba.wait_for_timeout(600) ;          nova_aba.get_by_role("link", name="Nota Fiscal").hover()
                            #nova_aba.wait_for_timeout(600);            nova_aba.get_by_role("link", name="NF Saída Item Avulso", exact=True).click()   
                            #nova_aba.wait_for_timeout(600)              
                            # ----------------  CABEÇARIO ----------------------
                    

                            for idx, row in df.iterrows():   

                                # Inicializa a coluna se não existir
                                valor_erro1 = row.get("baixado")

                                if pd.isna(valor_erro1) or str(valor_erro1).strip() == "":
                                    valor_erro1 = row.get("baixado")

                                # se tiver qualquer valor, pula
                                if pd.notna(valor_erro1) and str(valor_erro1).strip():
                                    print(f"Linha {idx} já possui valor '{valor_erro1}', pulando...")
                                    continue

                                #time.sleep(2.9)

                                import re
                                clicou = clicar_em_frame_recursivo(nova_aba, "button", "OK")
                                if clicou:
                                    print("✅ OK clicado")
                                else:
                                    time.sleep(0.1)
                                
                                nova_aba.wait_for_timeout(600) ;           nova_aba.get_by_text("Produtos", exact=True).click()
                                nova_aba.wait_for_timeout(600) ;          nova_aba.get_by_role("link", name="Nota Fiscal").hover()
                                nova_aba.wait_for_timeout(600);            nova_aba.get_by_role("link", name="NF Saída Item Avulso", exact=True).click()   
                                nova_aba.wait_for_timeout(600)              
                    
                                
                                    
                                Chassi = str(row.get("Tipo chassi", "") or "").strip().upper()  # Chassi
                                print(Chassi)
                                NotaFical = re.sub(r'[^0-9]', '', str(row["NF montadora"]))    # Nota Fiscal
                                print(NotaFical)

                                from decimal import Decimal, InvalidOperation

                                valor_str = str(row.get("Valor NF concessionária", "") or "").strip()

                                try:
                                    # Formato BR: "1.234,56" → tem vírgula como decimal
                                    if "," in valor_str:
                                        valor = Decimal(valor_str.replace(".", "").replace(",", "."))
                                    # Formato float/EN: "280.938" → ponto já é decimal
                                    else:
                                        valor = Decimal(valor_str)

                                    ComissaoVenda = f"{valor:.2f}".replace(".", ",")
                                except (InvalidOperation, ValueError):
                                    ComissaoVenda = "0,00"

                                print(ComissaoVenda)



                                
                                # ----------------  +  ---------------------
                                #selecionar_em_frame_click(nova_aba, "#INSERT", "+ selecionada com sucesso no sistema!", 30)                     
                                # ----------------  +  ---------------------
                                NotaFical666 = re.sub(r'[^0-9]', '', str(row["Mensagem_FATURAMENTO DE COMIÇÃO"]))    # Nota Fiscal
                                print(NotaFical666)
                                
                                # ----------------  Empresa  ---------------------
                                selecionar_em_frame_digitar(nova_aba, "#vNOTAFISCAL_NUMERO", f"{NotaFical666}", "Pessoa digitada com sucesso no sistema!", 30)
                                # ----------------  Empresa  ---------------------
                                



                               


                                # ----------------  Atualizar  ---------------------
                                selecionar_em_frame_click(nova_aba, "#IMGREFRESH", "+ selecionada com sucesso no sistema!", 30)                     
                                # ----------------  Atualizar  ---------------------
                                nova_aba.wait_for_timeout(3000)

                                # ----------------  Imprimir e baixar PDF ---------------------
                                print("⏳ Clicando em imprimir e forçando o download nativo do arquivo puro...")
                                
                                nome_arquivo_pdf = f"NFSe_{NotaFical666}.pdf"
                                import os
                                caminho_pdf = os.path.join(os.getcwd(), nome_arquivo_pdf)

                                # Roteador para forçar o Servidor a enviar o PDF como um "Download" (attachment)
                                # Em vez de abrir na tela para visualização.
                                def interceptar_e_forcar_download(route):
                                    try:
                                        url = route.request.url.lower()
                                        # Só precisamos interceptar a requisição final do report
                                        if "aprc_nfseemitirrps" in url or "pdf" in url:
                                            # Faz a requisição ao servidor
                                            response = route.fetch()
                                            
                                            # Se realmente for um PDF, forçamos o download
                                            if "application/pdf" in response.headers.get("content-type", "").lower() or "aprc_nfseemitirrps" in url:
                                                headers = response.headers.copy()
                                                # O pulo do gato: forçar o navegador a baixar em vez de abrir
                                                headers["Content-Disposition"] = 'attachment; filename="NFSe.pdf"'
                                                
                                                route.fulfill(
                                                    status=response.status,
                                                    headers=headers,
                                                    body=response.body()
                                                )
                                                return
                                        
                                        # Caso não seja o nosso alvo, continua normal
                                        route.continue_()
                                    except Exception as e:
                                        print(f"Aviso no roteamento: {e}")
                                        route.continue_()

                                # Habilita o interceptador exclusivo para forçar o header de download
                                nova_aba.route("**/*", interceptar_e_forcar_download)
                                                     
                                try:
                                    # Espera o arquivo ser baixado automaticamente graças ao nosso interceptador
                                    with nova_aba.expect_download(timeout=60000) as download_info:
                                        selecionar_em_frame_click(nova_aba, "#vIMPRIME_0001", "Botão de imprimir clicado", 30)                     
                                    
                                    # Salva direto da fonte
                                    download = download_info.value
                                    download.save_as(caminho_pdf)
                                    print(f"✅ PDF nativo interceptado via rede e forçado para download automático: {caminho_pdf}")
                                    
                                    # Como forçamos o download, a janela de visualização do navegador pode ficar em branco ou abrir a casca vazia.
                                    # Tentamos fechá-la:
                                    try:
                                        nova_aba.wait_for_timeout(1500)
                                        fechar_btn = nova_aba.locator("div.gx-opentabs-text", has_text="aprc_nfseemitirrps").locator("xpath=..").locator("div.gx-tab-close-icon")
                                        if fechar_btn.count() > 0 and fechar_btn.first.is_visible():
                                            fechar_btn.first.click()
                                        else:
                                            fechar_ativo = nova_aba.locator(".gx-tab-close-icon").last
                                            if fechar_ativo.is_visible():
                                                fechar_ativo.click()
                                    except Exception as e:
                                        pass
                                        
                                except Exception as e:
                                    print(f"❌ Erro ao capturar o PDF como download: {e}")
                                    raise e
                                finally:
                                    # Sempre desabilitar o interceptador após o processo da linha
                                    try:
                                        nova_aba.unroute("**/*", interceptar_e_forcar_download)
                                    except:
                                        pass
                                # ----------------  Imprimir e baixar PDF ---------------------

                               
                                #asdkmnaskjdnsajndfsz

                                
                                # Grava no DataFrame usando o índice atual (idx)
                                df.loc[idx, "baixado"] = "deu certo"

                                # Salva de volta no Excel
                                with pd.ExcelWriter(arquivo_excel, engine="openpyxl", mode="a", if_sheet_exists="overlay") as writer:
                                    df.to_excel(writer, sheet_name=aba, index=False, startrow=0)

                                clicou = clicar_em_frame_recursivo(nova_aba, "button", "OK")
                                if clicou:
                                    print("✅ OK clicado")
                                else:
                                    time.sleep(0.1)


                                continue


                        
                return "STOP"
                            
                                

                            
        except Exception as e:
            print(f"\n❌ Erro Crítico: {e}")
            print("\nDICA: Se o erro for 'Executable doesn't exist', instale o Google Chrome")
            print("ou remova a linha 'channel=\"chrome\"' do código.")
            traceback.print_exc()
            print("🔁 Tentando novamente após 1s...")            
            
            time.sleep(1)

            erro_count += 1

            if erro_count == 2:
                
                print("2 erros ")


                # Preenche a última linha com a data encontrada
                df.loc[idx, "ERRO_FATURAMENTO DE COMIÇÃO"] = e

                # Salva de volta no Excel
                with pd.ExcelWriter(arquivo_excel, engine="openpyxl", mode="a", if_sheet_exists="overlay") as writer:
                    df.to_excel(writer, sheet_name=aba, index=False, startrow=0)

                erro_count = 0  # reseta o contador
                time.sleep(1)
                return "STOP"
                

            else:
                
                print("Continuando na mesma nota até dar   2   'erros' ...")
                time.sleep(1)              



if __name__ == "__main__":

    while True:
        status = executar_faturamendo_de_comissao()

        if status == "STOP":     # ⬅️ Agora funciona
            break

    print("✔ Finalizado. Última linha processada.")
