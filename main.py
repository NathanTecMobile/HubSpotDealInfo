from flask import Flask, jsonify
import requests
import os
import json
from datetime import datetime

app = Flask(__name__)


class DealDataStructure:

    @staticmethod
    def get_properties_list():
        return [
            # Deal Information
            "dealname",
            "dealtype",
            "description",
            "hs_all_accessible_team_ids",
            "hs_all_assigned_business_unit_ids",
            "hs_all_owner_ids",
            "hs_all_team_ids",
            "hs_created_by_user_id",
            "hs_createdate",
            "hs_deal_score",
            "hs_deal_stage_probability",
            "hs_deal_stage_probability_shadow",
            "hs_forecast_amount",
            "hs_forecast_probability",
            "hs_has_empty_conditional_stage_properties",
            "hs_is_closed",
            "hs_is_closed_count",
            "hs_is_in_first_deal_stage",
            "hs_is_open_count",
            "hs_likelihood_to_close",
            "hs_manual_forecast_category",
            "hs_merged_object_ids",
            "hs_next_step",
            "hs_next_step_updated_at",
            "hs_notes_last_activity",
            "hs_notes_next_activity",
            "hs_notes_next_activity_type",
            "hs_num_target_accounts",
            "hs_object_id",
            "hs_object_source",
            "hs_object_source_detail_1",
            "hs_object_source_detail_2",
            "hs_object_source_detail_3",
            "hs_object_source_id",
            "hs_object_source_label",
            "hs_object_source_user_id",
            "hs_pinned_engagement_id",
            "hs_predicted_amount",
            "hs_predicted_amount_in_home_currency",
            "hs_priority",
            "hs_projected_amount",
            "hs_projected_amount_in_home_currency",
            "hs_read_only",
            "hs_sales_email_last_replied",
            "hs_shared_team_ids",
            "hs_shared_user_ids",
            "hs_source_object_id",
            "hs_tag_ids",
            "hubspot_owner_id",
            "hubspot_team_id",
            "id_do_negocio__plooms_",
            "inicio_da_vigencia",
            "itens_para_cotacao",
            "justificativa_do_motivo_de_perda",
            "link_assinatura",
            "meses",
            "modelo_de_pacote_de_servicos",
            "nome_da_empresa",
            "o_que_precisa_ser_cotado_",
            "origem_do_negocio",
            "pacote_premium_de_servicos__ingles_",
            "prazo_de_entrega_proposta_",
            "prazo_do_projeto",
            "prazo_do_projeto_meses",
            "precisa_de_cotacao_de_compras_",
            "proposta_prorrogada_",
            "quais_servicos_voce_gostaria_de_orcar_",
            "resumo_do_negocio",
            "servico_de_instalacao",
            "servicos_inclusos",
            "situacao",
            "tipo_de_equipamentos",
            "tipo_de_frete",
            "tipo_de_retencao",
            "titulo_do_negocio_esta_no_padrao_",
            "valor_considerado_para_comissao",
            "brindes_inclusos",
            "escrita_livre_servicos_inclusos",
            "informacoes_para_logistica",
            "numero_da_proposta_prorrogada",
            "numero_da_o_s",
            "condicoes_de_pagamento",
            "informacoes_financeiras",
            "closedate",
            "prazo_de_entrega_proposta_",
            "acessorios_inclusos",

            # Informações de Compras
            "cotacao",
            "data_da_compra",
            "ficha_tecnica",
            "fornecedor",
            "ha_necessidade_de_compra_de_aparelhos_e_acessorios",
            "numero_da_nf",
            "o_que_esta_sendo_orcado",
            "preco_de_compra",
            "previsao_de_recebimento_da_compra",

            # Informações de Entrega
            "anexar_planilha_com_enderecos",
            "cep",
            "cidade",
            "complemento",
            "cpf__informe_caso_a_entrega_seja_em_outro_estado_",
            "dados_do_recebedor__nome_e_telefone_",
            "data_de_recebimento",
            "data_de_recebimento_tec",
            "data_do_envio",
            "endereco_de_entrega",
            "endereco_de_retirada",
            "estado",
            "frete",
            "prazo_de_entrega_no_cliente",
            "quem_recebeu",
            "detalhes_do_frete",
            "valor_total_do_frete",

            # Informações do Financeiro
            "cadastro_aprovado",
            "contrato_enviado",
            "os_emitida_",

            # Recurring Revenue Information
            "recurring_revenue_amount",
            "recurring_revenue_deal_type",
            "recurring_revenue_inactive_date",
            "recurring_revenue_inactive_reason",

            # Additional Properties
            "amount",
            "closedate",
            "pipeline",
            "dealstage"
        ]

    @staticmethod
    def structure_deal_data(deal_data, quotes_details, line_items_details,
                            contact_data):
        properties = deal_data.get("properties", {})
        contact_properties = contact_data.get("properties",
                                              {}) if contact_data else {}

        return {
            "deal": {
                "basic_info": {
                    "id": deal_data.get("id"),
                    "name": properties.get("dealname"),
                    "amount": properties.get("amount"),
                    "status": properties.get("dealstage"),
                    "type": properties.get("dealtype"),
                    "pipeline": properties.get("pipeline"),
                    "create_date": properties.get("hs_createdate"),
                    "close_date": properties.get("closedate"),
                    "description": properties.get("description"),
                    "owner": deal_data.get("owner"),
                    "company": {
                        "name":
                        deal_data.get("company", {}).get("properties",
                                                         {}).get("name"),
                        "cnpj":
                        deal_data.get("company", {}).get("properties",
                                                         {}).get("cnpj_v2"),
                        "razao_social":
                        deal_data.get("company",
                                      {}).get("properties",
                                              {}).get("razao_social"),
                        "dia_de_vencimento":
                        deal_data.get("company", {}).get("properties",
                                                         {}).get("dia_de_vencimento__cobranca_"),
                        "dia_de_vencimento_cp":
                        deal_data.get("company", {}).get("properties",
                                                         {}).get("dia_de_vencimento__cobranca_cp_")
                    }
                },
                "hubspot_metadata": {
                    "object_id":
                    properties.get("hs_object_id"),
                    "created_by":
                    properties.get("hs_created_by_user_id"),
                    "owner_id":
                    properties.get("hubspot_owner_id"),
                    "team_id":
                    properties.get("hubspot_team_id"),
                    "all_owner_ids":
                    properties.get("hs_all_owner_ids"),
                    "all_team_ids":
                    properties.get("hs_all_team_ids"),
                    "business_unit_ids":
                    properties.get("hs_all_assigned_business_unit_ids"),
                    "shared_team_ids":
                    properties.get("hs_shared_team_ids"),
                    "shared_user_ids":
                    properties.get("hs_shared_user_ids"),
                    "tag_ids":
                    properties.get("hs_tag_ids"),
                    "source": {
                        "id": properties.get("hs_object_source_id"),
                        "label": properties.get("hs_object_source_label"),
                        "user_id": properties.get("hs_object_source_user_id"),
                        "detail_1":
                        properties.get("hs_object_source_detail_1"),
                        "detail_2":
                        properties.get("hs_object_source_detail_2"),
                        "detail_3": properties.get("hs_object_source_detail_3")
                    }
                },
                "deal_metrics": {
                    "deal_score":
                    properties.get("hs_deal_score"),
                    "stage_probability":
                    properties.get("hs_deal_stage_probability"),
                    "forecast_amount":
                    properties.get("hs_forecast_amount"),
                    "forecast_probability":
                    properties.get("hs_forecast_probability"),
                    "predicted_amount":
                    properties.get("hs_predicted_amount"),
                    "projected_amount":
                    properties.get("hs_projected_amount"),
                    "is_closed":
                    properties.get("hs_is_closed"),
                    "is_closed_count":
                    properties.get("hs_is_closed_count"),
                    "is_open_count":
                    properties.get("hs_is_open_count"),
                    "next_step":
                    properties.get("hs_next_step"),
                    "next_step_updated_at":
                    properties.get("hs_next_step_updated_at")
                },
                "project_info": {
                    "prazo_projeto":
                    properties.get("prazo_do_projeto"),
                    "prazo_meses":
                    properties.get("prazo_do_projeto_meses"),
                    "inicio_vigencia":
                    properties.get("inicio_da_vigencia"),
                    "meses":
                    properties.get("meses"),
                    "resumo_negocio":
                    properties.get("resumo_do_negocio"),
                    "servicos_inclusos":
                    properties.get("servicos_inclusos"),
                    "servico_instalacao":
                    properties.get("servico_de_instalacao"),
                    "tipo_equipamentos":
                    properties.get("tipo_de_equipamentos"),
                    "tipo_frete":
                    properties.get("tipo_de_frete"),
                    "tipo_retencao":
                    properties.get("tipo_de_retencao"),
                    "modelo_pacote_servicos":
                    properties.get("modelo_de_pacote_de_servicos"),
                    "pacote_premium_servicos":
                    properties.get("pacote_premium_de_servicos__ingles_"),
                    "situacao":
                    properties.get("situacao"),
                    "valor_considerado":
                    properties.get("valor_considerado_para_comissao"),
                    "origem_negocio":
                    properties.get("origem_do_negocio"),
                    "id_plooms":
                    properties.get("id_do_negocio__plooms_"),
                    "brindes_inclusos":
                    properties.get("brindes_inclusos"),
                    "escrita_livre_servicos_inclusos":
                    properties.get("escrita_livre_servicos_inclusos"),
                    "informacoes_para_logistica":
                    properties.get("informacoes_para_logistica"),
                    "numero_da_proposta_prorrogada":
                    properties.get("numero_da_proposta_prorrogada"),
                    "numero_da_os":
                    properties.get("numero_da_o_s"),
                    "condicoes_de_pagamento":
                    properties.get("condicoes_de_pagamento"),
                    "informacoes_financeiras":
                    properties.get("informacoes_financeiras"),
                    "data_fechamento":
                    properties.get("closedate"),
                    "prazo_entrega_proposta":
                    properties.get("prazo_de_entrega_proposta_"),
                    "acessorios_inclusos": properties.get("acessorios_inclusos")
                },
                "delivery_info": {
                    "endereco":
                    properties.get("endereco_de_entrega"),
                    "complemento":
                    properties.get("complemento"),
                    "cidade":
                    properties.get("cidade"),
                    "estado":
                    properties.get("estado"),
                    "cep":
                    properties.get("cep"),
                    "endereco_retirada":
                    properties.get("endereco_de_retirada"),
                    "recebedor":
                    properties.get("dados_do_recebedor__nome_e_telefone_"),
                    "data_entrega":
                    properties.get("data_de_recebimento"),
                    "data_recebimento_tec":
                    properties.get("data_de_recebimento_tec"),
                    "data_envio":
                    properties.get("data_do_envio"),
                    "quem_recebeu":
                    properties.get("quem_recebeu"),
                    "prazo_entrega":
                    properties.get("prazo_de_entrega_no_cliente"),
                    "frete":
                    properties.get("frete"),
                    "cpf_outro_estado":
                    properties.get(
                        "cpf__informe_caso_a_entrega_seja_em_outro_estado_"),
                    "planilha_enderecos":
                    properties.get("anexar_planilha_com_enderecos"),
                    "detalhes_do_frete":
                    properties.get("detalhes_do_frete"),
                    "valor_total_do_frete":
                    properties.get("valor_total_do_frete")
                },
                "purchase_info": {
                    "cotacao":
                    properties.get("cotacao"),
                    "fornecedor":
                    properties.get("fornecedor"),
                    "data_compra":
                    properties.get("data_da_compra"),
                    "ficha_tecnica":
                    properties.get("ficha_tecnica"),
                    "numero_nf":
                    properties.get("numero_da_nf"),
                    "items_orcados":
                    properties.get("o_que_esta_sendo_orcado"),
                    "preco_compra":
                    properties.get("preco_de_compra"),
                    "previsao_recebimento":
                    properties.get("previsao_de_recebimento_da_compra"),
                    "necessidade_compra":
                    properties.get(
                        "ha_necessidade_de_compra_de_aparelhos_e_acessorios"),
                    "precisa_cotacao":
                    properties.get("precisa_de_cotacao_de_compras_"),
                    "itens_cotacao":
                    properties.get("itens_para_cotacao"),
                    "servicos_orcar":
                    properties.get("quais_servicos_voce_gostaria_de_orcar_")
                },
                "financial_info": {
                    "cadastro_aprovado":
                    properties.get("cadastro_aprovado"),
                    "contrato_assinado":
                    properties.get("contrato_enviado"),
                    "os_emitida":
                    properties.get("os_emitida_"),
                    "justificativa_perda":
                    properties.get("justificativa_do_motivo_de_perda"),
                    "recurring_revenue": {
                        "amount":
                        properties.get("recurring_revenue_amount"),
                        "deal_type":
                        properties.get("recurring_revenue_deal_type"),
                        "inactive_date":
                        properties.get("recurring_revenue_inactive_date"),
                        "inactive_reason":
                        properties.get("recurring_revenue_inactive_reason")
                    }
                }
            },
            "quotes": [{
                "id":
                quote.get("id"),
                "title":
                quote.get("properties", {}).get("hs_title"),
                "status":
                quote.get("properties", {}).get("hs_status"),
                "expiration_date":
                quote.get("properties", {}).get("hs_expiration_date"),
                "total_amount":
                quote.get("properties", {}).get("hs_total_amount"),
                "document_url":
                quote.get("properties", {}).get("hs_quote_pdf_url"),
                "quote_number":
                quote.get("properties", {}).get("hs_quote_number"),
                "hs_archived":
                quote.get("properties", {}).get("hs_archived")
            } for quote in quotes_details],
            "line_items": [{
                "id":
                item.get("id"),
                "name":
                item.get("properties", {}).get("name"),
                "hs_sku":
                item.get("properties", {}).get("hs_sku"),
                "quantity":
                item.get("properties", {}).get("quantity"),
                "price":
                item.get("properties", {}).get("price"),
                "total_amount":
                item.get("properties", {}).get("hs_total_amount"),
                "amount":
                item.get("properties", {}).get("amount"),
                "description":
                item.get("properties", {}).get("description"),
                "diarias_ou_meses":
                item.get("properties", {}).get("diarias_ou_meses"),
                "discount":
                item.get("properties", {}).get("discount"),
                "term_in_months":
                item.get("properties", {}).get("hs_term_in_months"),
                "inicio_projeto":
                item.get("properties", {}).get("inicio_do_projeto"),
                "termino_projeto":
                item.get("properties", {}).get("termino_do_projeto"),
                "tipo_produto":
                item.get("properties", {}).get("tipo_de_produto"),
                "vigencia":
                item.get("properties", {}).get("vigencia"),
                "vigencia_curto_prazo":
                item.get("properties", {}).get("vigencia_curto_prazo__meses_"),
                "prazo_v2":
                item.get("properties", {}).get("prazo_v2"),
                "hs_discount_percentage":
                item.get("properties", {}).get("hs_discount_percentage"),
                "hs_total_discount":
                item.get("properties", {}).get("hs_total_discount"),
            } for item in line_items_details],
            "contact": {
                "id":
                contact_data.get("id") if contact_data else None,
                "nome_completo":
                f"{contact_properties.get('firstname', '')} {contact_properties.get('lastname', '')}"
                .strip(),
                "email":
                contact_properties.get("email"),
                "telefone":
                contact_properties.get("phone")
            }
        }


class HubspotAPI:

    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://api.hubapi.com"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

    def get_deal(self, deal_id):
        properties = DealDataStructure.get_properties_list()
        url = f"{self.base_url}/crm/v3/objects/deals/{deal_id}?properties={','.join(properties)}"
        deal_response = requests.get(url, headers=self.headers)
        deal_data = deal_response.json()

        # Adiciona informações do proprietário
        owner_id = deal_data.get("properties", {}).get("hubspot_owner_id")
        if owner_id:
            deal_data["owner"] = self.get_owner_name(owner_id)

        deal_data["company"] = self.get_associated_company(deal_id)

        return deal_data

    def get_quotes(self, deal_id):
        url = f"{self.base_url}/crm/v4/objects/deals/{deal_id}/associations/quotes"
        quotes_data = requests.get(url, headers=self.headers).json()

        quotes_details = []
        for quote in quotes_data.get("results", []):
            quote_id = quote.get("toObjectId")
            quote_details = self.get_quote_details(quote_id)
            if quote_details and quote_details.get(
                    "properties", {}).get("hs_archived") is None:
                quotes_details.append(quote_details)
        return quotes_details

    def get_quote_details(self, quote_id):
        quote_properties = "hs_title,hs_status,hs_expiration_date,hs_total_amount,hs_proposal_document_url,hs_quote_document_url,hs_quote_pdf_url,hs_document_url,hs_quote_number,hs_archived"
        url = f"{self.base_url}/crm/v3/objects/quotes/{quote_id}?properties={quote_properties}"
        response = requests.get(url, headers=self.headers)
        return response.json() if response.status_code == 200 else None

    def get_line_items(self, deal_id):
        url = f"{self.base_url}/crm/v4/objects/deals/{deal_id}/associations/line_items"
        line_items_data = requests.get(url, headers=self.headers).json()

        line_items_details = []
        for item in line_items_data.get("results", []):
            item_id = item.get("toObjectId")
            item_details = self.get_line_item_details(item_id)
            if item_details:
                line_items_details.append(item_details)
        return line_items_details

    def get_line_item_details(self, item_id):
        item_properties = "name,quantity,price,hs_total_amount,amount,description,diarias_ou_meses,discount,hs_term_in_months,inicio_do_projeto,termino_do_projeto,tipo_de_produto,vigencia,vigencia_curto_prazo__meses_,hs_sku,prazo_v2,hs_discount_percentage,hs_total_discount"
        url = f"{self.base_url}/crm/v3/objects/line_items/{item_id}?properties={item_properties}"
        response = requests.get(url, headers=self.headers)
        return response.json() if response.status_code == 200 else None

    def get_owner_name(self, owner_id):
        url = f"{self.base_url}/crm/v3/owners/{owner_id}"
        response = requests.get(url, headers=self.headers)
        if response.status_code == 200:
            owner_data = response.json()
            return {
                "id": owner_id,
                "firstName": owner_data.get("firstName"),
                "lastName": owner_data.get("lastName"),
                "email": owner_data.get("email")
            }
        return None

    def get_associated_company(self, deal_id):
        # Busca associações com empresas
        url = f"{self.base_url}/crm/v4/objects/deals/{deal_id}/associations/companies"
        response = requests.get(url, headers=self.headers)
        if response.status_code != 200:
            return None

        companies = response.json().get("results", [])
        if not companies:
            return None

        # Busca detalhes da primeira empresa associada
        company_id = companies[0].get("toObjectId")
        company_url = f"{self.base_url}/crm/v3/objects/companies/{company_id}?properties=name,cnpj_v2,razao_social,dia_de_vencimento__cobranca_,dia_de_vencimento__cobranca_cp_"
        company_response = requests.get(company_url, headers=self.headers)

        if company_response.status_code == 200:
            return company_response.json()
        return None

    def get_contact(self, deal_id):
        # Primeiro busca as associações de contato
        url = f"{self.base_url}/crm/v3/objects/deals/{deal_id}/associations/contacts"
        response = requests.get(url, headers=self.headers)
        if response.status_code != 200:
            return None

        contacts = response.json().get("results", [])
        if not contacts:
            return None

        # Busca os detalhes do primeiro contato associado
        contact_id = contacts[0].get("id")
        contact_properties = "email,firstname,lastname,phone,hs_object_id"
        contact_url = f"{self.base_url}/crm/v3/objects/contacts/{contact_id}?properties={contact_properties}"
        contact_response = requests.get(contact_url, headers=self.headers)

        if contact_response.status_code == 200:
            return contact_response.json()
        return None


class DealIntegration:

    def __init__(self, api_key):
        self.hubspot = HubspotAPI(api_key)

    def get_deal_data(self, deal_id):
        try:
            # Obter dados do negócio
            deal_data = self.hubspot.get_deal(deal_id)

            # Obter quotes
            quotes_details = self.hubspot.get_quotes(deal_id)

            # Obter line items
            line_items_details = self.hubspot.get_line_items(deal_id)

            # Obter dados do contato
            contact_data = self.hubspot.get_contact(deal_id)

            # Estruturar dados
            return DealDataStructure.structure_deal_data(
                deal_data, quotes_details, line_items_details, contact_data)
        except Exception as e:
            return {"error": str(e)}


# Inicialização da API
api_key = os.environ.get('HUBSPOT_API_KEY')
deal_integration = DealIntegration(api_key)


@app.route('/deal/<deal_id>', methods=['GET'])
def get_deal(deal_id):
    try:
        result = deal_integration.get_deal_data(deal_id)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "ok", "timestamp": datetime.now().isoformat()})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
