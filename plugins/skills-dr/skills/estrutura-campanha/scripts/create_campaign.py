#!/usr/bin/env python3
"""
Template parametrizavel para subir campanha, conjunto e anuncios no Meta Ads
via Graph API.

NAO CONTEM NENHUMA CREDENCIAL. Antes de rodar:

    export META_ACCESS_TOKEN="seu_token_de_longa_duracao"
    export META_AD_ACCOUNT_ID="act_XXXXXXXXXXXX"

E preencha o bloco CONFIG abaixo.

Principios aplicados (ver SKILL.md):
  - todas as otimizacoes automaticas de criativo DESLIGADAS
  - UTMs fixos e identicos em todo anuncio
  - customizacao de midia por posicionamento quando ha dois formatos
  - exclusao do publico de compradores
  - agendamento para 04:00 do dia seguinte no fuso da conta, publicado ATIVADO
  - verificacao final lendo tudo de volta da API

Uso:
    python3 create_campaign.py            # cria e verifica
    python3 create_campaign.py --dry-run  # so imprime o payload
"""

import json
import os
import sys
import time
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import requests

# =============================================================================
# CONFIG — preencha tudo abaixo. Nenhum valor real deve ser commitado.
# =============================================================================

API_VERSION = "v21.0"
GRAPH = f"https://graph.facebook.com/{API_VERSION}"

# --- Ativos da conta -------------------------------------------------------
PIXEL_ID = ""                 # ID do pixel / dataset de conversao
PAGE_ID = ""                  # ID da pagina do Facebook
INSTAGRAM_ACTOR_ID = ""       # opcional; deixe "" para nao usar
EXCLUDED_AUDIENCE_IDS = []    # IDs de publico de compradores a excluir. Ex: ["123..."]

# --- Fuso da conta de anuncios ---------------------------------------------
# ATENCAO: e o fuso DA CONTA, nao o seu. Confira em /act_.../?fields=timezone_name
ACCOUNT_TIMEZONE = "America/Sao_Paulo"

# --- Estrutura -------------------------------------------------------------
CAMPAIGN_NAME = "OFERTA | TESTE | 01"
ADSET_NAME = "ABERTO | 18-65 | BR"

DAILY_BUDGET_CENTS = 5000     # orcamento diario em centavos da moeda da conta
BUDGET_LEVEL = "adset"        # "adset" (ABO) ou "campaign" (CBO)
BID_STRATEGY = "LOWEST_COST_WITHOUT_CAP"
BID_AMOUNT_CENTS = None       # obrigatorio se BID_STRATEGY usar teto/meta

# --- Segmentacao -----------------------------------------------------------
TARGETING = {
    "geo_locations": {"countries": ["BR"]},
    "age_min": 18,
    "age_max": 65,
    # "genders": [1],           # 1 = masculino, 2 = feminino. Omitir = todos
    # posicionamentos automaticos = simplesmente NAO enviar publisher_platforms
}

# --- Destino ---------------------------------------------------------------
LANDING_URL = "https://exemplo.com/pagina"   # URL limpa, sem UTM

# --- Criativos -------------------------------------------------------------
# Um dict por anuncio. "feed" e obrigatorio; "story" e opcional (formato vertical).
# type: "image" ou "video". Para video, "thumb" e o caminho da imagem de capa.
CREATIVES = [
    {
        "ad_name": "CRIATIVO-01",
        "type": "image",
        "feed": "/caminho/para/criativo01_feed.jpg",
        "story": "",                       # "" = sem versao vertical
        "primary_text": "Texto principal do anuncio.",
        "headline": "Titulo curto",
        "description": "Descricao opcional",
    },
]

# --- Defaults fixos (ver tabela no SKILL.md) -------------------------------
OBJECTIVE = "OUTCOME_SALES"
OPTIMIZATION_GOAL = "OFFSITE_CONVERSIONS"
CUSTOM_EVENT_TYPE = "PURCHASE"
BILLING_EVENT = "IMPRESSIONS"
ATTRIBUTION_SPEC = [
    {"event_type": "CLICK_THROUGH", "window_days": 7},
    {"event_type": "VIEW_THROUGH", "window_days": 1},
]
CALL_TO_ACTION = "LEARN_MORE"
STATUS = "ACTIVE"

# UTM fixo. O ID junto do nome e o que permite reconciliar venda depois,
# porque a UTM CONGELA o nome da primeira publicacao.
URL_TAGS = (
    "utm_source=FB"
    "&utm_campaign={{campaign.name}}|{{campaign.id}}"
    "&utm_medium={{adset.name}}|{{adset.id}}"
    "&utm_content={{ad.name}}|{{ad.id}}"
    "&utm_term={{placement}}"
)

# Todas as otimizacoes automaticas de criativo desligadas.
# Se a conta expor um enhancement novo, adicione aqui com "OPT_OUT".
DEGREES_OF_FREEDOM = {
    "creative_features_spec": {
        f: {"enroll_status": "OPT_OUT"}
        for f in (
            "standard_enhancements",
            "image_brightness_and_contrast",
            "image_templates",
            "image_touchups",
            "text_optimizations",
            "text_generation",
            "enhance_cta",
            "video_auto_crop",
            "video_filtering",
            "video_highlight",
            "add_text_overlay",
            "adapt_to_placement",
            "site_extensions",
            "catalog_feed_tags",
            "carousel_to_video",
            "profile_card",
            "description_automation",
            "media_liquidity_animated_image",
        )
    }
}

# =============================================================================
# INFRA
# =============================================================================

TOKEN = os.environ.get("META_ACCESS_TOKEN", "")
ACCOUNT_ID = os.environ.get("META_AD_ACCOUNT_ID", "")
DRY_RUN = "--dry-run" in sys.argv


def fail(msg):
    print(f"\n[ERRO] {msg}\n")
    sys.exit(1)


def api(method, path, payload=None, files=None):
    """Chamada a Graph API. Levanta erro legivel em vez de dict cru."""
    url = f"{GRAPH}/{path.lstrip('/')}"
    data = dict(payload or {})
    data["access_token"] = TOKEN

    # campos aninhados vao como JSON string
    for k, v in list(data.items()):
        if isinstance(v, (dict, list)):
            data[k] = json.dumps(v)

    if DRY_RUN and method == "POST":
        print(f"\n[DRY-RUN] POST {path}")
        print(json.dumps({k: v for k, v in data.items() if k != "access_token"},
                         indent=2, ensure_ascii=False))
        return {"id": f"DRYRUN_{path.replace('/', '_')}"}

    r = requests.request(method, url, data=data, files=files, timeout=180)
    if not r.ok:
        try:
            err = r.json()["error"]
            detail = err.get("error_user_msg") or err.get("message")
            code = err.get("code")
            fail(f"{method} {path} -> [{code}] {detail}\n{json.dumps(err, indent=2)}")
        except (KeyError, ValueError):
            fail(f"{method} {path} -> HTTP {r.status_code}: {r.text[:600]}")
    return r.json()


def start_time_4am():
    """04:00 do dia seguinte NO FUSO DA CONTA, em ISO 8601 com offset.

    4h e nao 00h porque a madrugada e janela de baixa conversao — comecar a
    meia-noite queima parte do orcamento diario nas piores horas.
    """
    tz = ZoneInfo(ACCOUNT_TIMEZONE)
    amanha = datetime.now(tz) + timedelta(days=1)
    return amanha.replace(hour=4, minute=0, second=0, microsecond=0).isoformat()


# =============================================================================
# 1. UPLOAD DE MIDIA
# =============================================================================

def upload_image(path):
    """Sobe imagem e devolve o image_hash."""
    with open(path, "rb") as fh:
        res = api("POST", f"{ACCOUNT_ID}/adimages",
                  files={os.path.basename(path): fh})
    if DRY_RUN:
        return "DRYRUN_HASH"
    images = res["images"]
    return images[next(iter(images))]["hash"]


def upload_video(path, timeout=900):
    """Sobe video e ESPERA terminar o processamento.

    Criar anuncio com video ainda processando retorna erro generico.
    """
    with open(path, "rb") as fh:
        res = api("POST", f"{ACCOUNT_ID}/advideos",
                  files={"source": fh})
    if DRY_RUN:
        return "DRYRUN_VIDEO"
    video_id = res["id"]

    inicio = time.time()
    while time.time() - inicio < timeout:
        st = api("GET", video_id, {"fields": "status"})
        fase = st.get("status", {}).get("video_status")
        if fase == "ready":
            return video_id
        if fase == "error":
            fail(f"Processamento do video {video_id} falhou.")
        time.sleep(10)
    fail(f"Video {video_id} nao ficou pronto em {timeout}s.")


# =============================================================================
# 2. CAMPANHA
# =============================================================================

def criar_campanha():
    payload = {
        "name": CAMPAIGN_NAME,
        "objective": OBJECTIVE,
        "status": STATUS,
        "special_ad_categories": [],
        "buying_type": "AUCTION",
    }
    if BUDGET_LEVEL == "campaign":
        payload["daily_budget"] = DAILY_BUDGET_CENTS
        payload["bid_strategy"] = BID_STRATEGY
    res = api("POST", f"{ACCOUNT_ID}/campaigns", payload)
    print(f"  campanha criada: {res['id']}")
    return res["id"]


# =============================================================================
# 3. CONJUNTO
# =============================================================================

def criar_conjunto(campaign_id):
    targeting = dict(TARGETING)
    if EXCLUDED_AUDIENCE_IDS:
        # exclui quem ja comprou: pagar impressao pra comprador queima CPA
        targeting["excluded_custom_audiences"] = [
            {"id": a} for a in EXCLUDED_AUDIENCE_IDS
        ]

    payload = {
        "name": ADSET_NAME,
        "campaign_id": campaign_id,
        "optimization_goal": OPTIMIZATION_GOAL,
        "billing_event": BILLING_EVENT,
        "attribution_spec": ATTRIBUTION_SPEC,
        "promoted_object": {
            "pixel_id": PIXEL_ID,
            "custom_event_type": CUSTOM_EVENT_TYPE,
        },
        "targeting": targeting,
        "start_time": start_time_4am(),
        "status": STATUS,
    }
    if BUDGET_LEVEL == "adset":
        payload["daily_budget"] = DAILY_BUDGET_CENTS
        payload["bid_strategy"] = BID_STRATEGY
        if BID_AMOUNT_CENTS:
            payload["bid_amount"] = BID_AMOUNT_CENTS

    res = api("POST", f"{ACCOUNT_ID}/adsets", payload)
    print(f"  conjunto criado: {res['id']} (inicio {payload['start_time']})")
    return res["id"]


# =============================================================================
# 4. CRIATIVOS E ANUNCIOS
# =============================================================================

def montar_object_story_spec(cr, midia_feed):
    """Monta o spec do post. Diferencia imagem de video."""
    link_data_comum = {
        "link": LANDING_URL,
        "message": cr["primary_text"],
        "name": cr["headline"],
        "description": cr.get("description", ""),
        "call_to_action": {
            "type": CALL_TO_ACTION,
            "value": {"link": LANDING_URL},
        },
    }
    if cr["type"] == "image":
        return {
            "page_id": PAGE_ID,
            "link_data": {**link_data_comum, "image_hash": midia_feed},
        }
    return {
        "page_id": PAGE_ID,
        "video_data": {
            "video_id": midia_feed,
            "message": cr["primary_text"],
            "title": cr["headline"],
            "link_description": cr.get("description", ""),
            "image_url": cr.get("thumb_url", ""),
            "call_to_action": {
                "type": CALL_TO_ACTION,
                "value": {"link": LANDING_URL},
            },
        },
    }


def montar_asset_feed_spec(cr, midia_feed, midia_story):
    """Customizacao de midia por posicionamento.

    Usado quando o criativo tem duas versoes de formato: a horizontal/quadrada
    vai pro feed, a vertical vai pra story e reels. Video 9:16 esticado no feed
    queima verba.
    """
    if cr["type"] == "image":
        imagens = [{"hash": midia_feed, "adlabels": [{"name": "feed"}]},
                   {"hash": midia_story, "adlabels": [{"name": "story"}]}]
        chave, itens = "images", imagens
    else:
        videos = [{"video_id": midia_feed, "adlabels": [{"name": "feed"}]},
                  {"video_id": midia_story, "adlabels": [{"name": "story"}]}]
        chave, itens = "videos", videos

    return {
        chave: itens,
        "bodies": [{"text": cr["primary_text"]}],
        "titles": [{"text": cr["headline"]}],
        "descriptions": [{"text": cr.get("description", "")}],
        "link_urls": [{"website_url": LANDING_URL}],
        "call_to_action_types": [CALL_TO_ACTION],
        "ad_formats": ["SINGLE_IMAGE" if cr["type"] == "image" else "SINGLE_VIDEO"],
        "asset_customization_rules": [
            {
                "customization_spec": {
                    "publisher_platforms": ["facebook", "instagram"],
                    "facebook_positions": ["feed"],
                    "instagram_positions": ["stream"],
                },
                f"{chave[:-1]}_label": {"name": "feed"},
            },
            {
                "customization_spec": {
                    "publisher_platforms": ["facebook", "instagram"],
                    "facebook_positions": ["story", "facebook_reels"],
                    "instagram_positions": ["story", "reels"],
                },
                f"{chave[:-1]}_label": {"name": "story"},
            },
        ],
    }


def criar_criativo(cr):
    subir = upload_image if cr["type"] == "image" else upload_video
    midia_feed = subir(cr["feed"])
    midia_story = subir(cr["story"]) if cr.get("story") else None

    payload = {
        "name": f"CR | {cr['ad_name']}",
        "url_tags": URL_TAGS,                    # UTM fixo, identico em todo anuncio
        "degrees_of_freedom_spec": DEGREES_OF_FREEDOM,  # enhancements OPT_OUT
        "contextual_multi_ads": {"enroll_status": "OPT_OUT"},  # multi-advertiser OFF
    }
    if INSTAGRAM_ACTOR_ID:
        payload["instagram_actor_id"] = INSTAGRAM_ACTOR_ID

    if midia_story:
        payload["object_story_spec"] = {"page_id": PAGE_ID}
        payload["asset_feed_spec"] = montar_asset_feed_spec(cr, midia_feed, midia_story)
    else:
        payload["object_story_spec"] = montar_object_story_spec(cr, midia_feed)

    res = api("POST", f"{ACCOUNT_ID}/adcreatives", payload)
    print(f"  criativo criado: {res['id']} ({cr['ad_name']})")
    return res["id"]


def criar_anuncio(adset_id, creative_id, nome):
    res = api("POST", f"{ACCOUNT_ID}/ads", {
        "name": nome,
        "adset_id": adset_id,
        "creative": {"creative_id": creative_id},
        "status": STATUS,
    })
    print(f"  anuncio criado: {res['id']} ({nome})")
    return res["id"]


# =============================================================================
# 5. VERIFICACAO — ler de volta
# =============================================================================

def verificar(campaign_id, adset_id, ad_ids):
    """O retorno de sucesso do POST e FALSO-POSITIVO em varios campos.

    A API aceita a criacao, devolve ID, e silenciosamente ignora ou sobrescreve
    parte do que foi enviado — principalmente os opt-outs de enhancement, a
    customizacao por posicionamento e o start_time. So esta publicado o que
    voltou correto no GET.
    """
    print("\n--- VERIFICACAO (lendo de volta) ---")
    divergencias = []

    c = api("GET", campaign_id, {"fields": "name,objective,status,daily_budget"})
    if c.get("objective") != OBJECTIVE:
        divergencias.append(f"campanha.objective = {c.get('objective')}")
    if c.get("status") != STATUS:
        divergencias.append(f"campanha.status = {c.get('status')}")
    print(f"  campanha: {c.get('name')} | {c.get('objective')} | {c.get('status')}")

    a = api("GET", adset_id, {
        "fields": "name,status,start_time,optimization_goal,billing_event,"
                  "attribution_spec,promoted_object,daily_budget,targeting"
    })
    if a.get("optimization_goal") != OPTIMIZATION_GOAL:
        divergencias.append(f"conjunto.optimization_goal = {a.get('optimization_goal')}")
    if a.get("billing_event") != BILLING_EVENT:
        divergencias.append(f"conjunto.billing_event = {a.get('billing_event')}")
    if a.get("status") != STATUS:
        divergencias.append(f"conjunto.status = {a.get('status')}")
    if not a.get("start_time", "").count("T04:"):
        divergencias.append(f"conjunto.start_time = {a.get('start_time')} (esperado 04:00)")
    if EXCLUDED_AUDIENCE_IDS and not a.get("targeting", {}).get("excluded_custom_audiences"):
        divergencias.append("conjunto: exclusao de compradores NAO aplicada")
    print(f"  conjunto: {a.get('name')} | inicio {a.get('start_time')} | {a.get('status')}")

    for ad_id in ad_ids:
        d = api("GET", ad_id, {
            "fields": "name,status,creative{id,url_tags,degrees_of_freedom_spec,"
                      "contextual_multi_ads,asset_feed_spec}"
        })
        cr = d.get("creative", {})
        if cr.get("url_tags") != URL_TAGS:
            divergencias.append(f"{d.get('name')}: url_tags divergente -> {cr.get('url_tags')}")
        dof = cr.get("degrees_of_freedom_spec", {}).get("creative_features_spec", {})
        ligados = [k for k, v in dof.items() if v.get("enroll_status") != "OPT_OUT"]
        if ligados:
            divergencias.append(f"{d.get('name')}: enhancements LIGADOS -> {ligados}")
        cma = cr.get("contextual_multi_ads", {}).get("enroll_status")
        if cma and cma != "OPT_OUT":
            divergencias.append(f"{d.get('name')}: multi-advertiser ads = {cma}")
        print(f"  anuncio: {d.get('name')} | {d.get('status')}")

    print("\n--- RESULTADO ---")
    if divergencias:
        print("DIVERGENCIAS ENCONTRADAS (corrija antes de considerar publicado):")
        for d in divergencias:
            print(f"  ! {d}")
    else:
        print("Tudo conforme o pedido.")
    return divergencias


# =============================================================================
# MAIN
# =============================================================================

def main():
    if not DRY_RUN:
        if not TOKEN:
            fail("META_ACCESS_TOKEN nao definido no ambiente.")
        if not ACCOUNT_ID.startswith("act_"):
            fail("META_AD_ACCOUNT_ID deve estar no formato act_XXXXXXXXXXXX.")
        if not PIXEL_ID or not PAGE_ID:
            fail("Preencha PIXEL_ID e PAGE_ID no bloco CONFIG.")

    print(f"Conta: {ACCOUNT_ID} | API {API_VERSION} | dry-run={DRY_RUN}")
    print("\n[1/4] Campanha")
    campaign_id = criar_campanha()

    print("\n[2/4] Conjunto")
    adset_id = criar_conjunto(campaign_id)

    print("\n[3/4] Criativos e anuncios")
    ad_ids = []
    for cr in CREATIVES:
        creative_id = criar_criativo(cr)
        ad_ids.append(criar_anuncio(adset_id, creative_id, cr["ad_name"]))

    if DRY_RUN:
        print("\n[4/4] Verificacao pulada em dry-run.")
        return

    print("\n[4/4] Verificacao")
    divergencias = verificar(campaign_id, adset_id, ad_ids)
    sys.exit(1 if divergencias else 0)


if __name__ == "__main__":
    main()
