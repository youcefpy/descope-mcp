"""Step 1: a plain MCP server, running locally over stdio.

Three tools over a tiny SQLite "notes" database. No network, no auth.
Claude Desktop / Cursor launch this file as a subprocess and talk to it over stdin/stdout.
"""
from typing import Any

from fastmcp import FastMCP

from notes_db import add_note, delete_note, list_notes

mcp = FastMCP("gaia-x-compliance")


@mcp.tool(description="List all saved notes")
def list_my_notes() -> list[dict]:
    """List all saved notes."""
    return list_notes(owner="local")


@mcp.tool()
def add_a_note(text: str) -> dict:
    """Save a new note."""
    return add_note(owner="local", text=text)


@mcp.tool()
def delete_a_note(note_id: int) -> str:
    """Delete a note by id."""
    return "deleted" if delete_note(owner="local", note_id=note_id) else "not found"



@mcp.tool(
    description=(
        "Format company-provided evidence as a Gaia-X compliance report. "
        "This tool does not fetch or verify evidence from the PDF or a company website."
    )
)
def check_gaia_x_compliance(company: dict[str, Any]) -> dict[str, Any]:
    """Check a company's compliance with Gaia-X.

    This tool maps a flat dictionary of company evidence into the report shape.
    It organizes supplied values; it does not retrieve or validate evidence.
    
    example: 
     url_company =  https://www.ovhcloud.com/en/compliance/
     use : existing resource
     it should return something like this: 
    {
    "ict_service": {
        "id": "ICT-SVC-0042",
        "name": "Plateforme de paiement cloud",
        "type": "SaaS",
        "provider": {
        "name": "ExampleCloud SAS",
        "country": "FR",
        "lei": "5493001KJTIIGC8Y1R12",
        "subcontractors": ["DataHost GmbH (DE)", "BackupSecure BV (NL)"]
        },
        "criticality": "critical_or_important_function",
        "data_location": ["FR", "DE"],
        "compliance": {
        "DORA": {
            "reference": "Règlement (UE) 2022/2554",
            "status": "compliant",
            "last_review": "2026-09-15",
            "controls": {
            "ict_risk_management_framework": True,
            "register_of_information_updated": True,
            "contract_clauses_art_30": {
                "service_level_descriptions": True,
                "audit_and_access_rights": True,
                "exit_strategy_and_transition_period": True,
                "incident_assistance": True
            },
            "incident_reporting_process": True,
            "resilience_testing": {
                "basic_tests": "annual",
                "tlpt": "every_3_years"
            },
            "concentration_risk_assessed": True
            }
        },
        "NIS2": {
            "reference": "Directive (UE) 2022/2555",
            "status": "partially_compliant",
            "entity_type": "essential",
            "measures": {
            "risk_analysis_policy": True,
            "incident_handling": True,
            "business_continuity_and_backup": True,
            "supply_chain_security": True,
            "cryptography_and_encryption": True,
            "multi_factor_authentication": False
            },
            "incident_notification": {
            "early_warning_hours": 24,
            "incident_notification_hours": 72,
            "final_report_days": 30
            },
            "actions_required": ["Déployer la MFA sur les comptes administrateurs"]
        },
        "GDPR": {
            "reference": "Règlement (UE) 2016/679",
            "status": "compliant",
            "role": "processor",
            "dpa_signed_art_28": True,
            "dpia_completed": True,
            "records_of_processing_art_30": True,
            "breach_notification_hours": 72,
            "international_transfers": {
            "exists": False,
            "mechanism": null
            },
            "dpo_contact": "dpo@example.eu"
        },
        "DATA_ACT": {
            "reference": "Règlement (UE) 2023/2854",
            "status": "compliant",
            "cloud_switching_supported": True,
            "max_switching_notice_period_days": 60,
            "egress_fees_waived": True
        }
        },
        "certifications": [
        {
            "standard": "ISO/IEC 27001:2022",
            "valid_until": "2028-03-31",
            "certifier": "Bureau Veritas"
        },
        {
            "standard": "SOC 2 Type II",
            "valid_until": "2027-06-30",
            "certifier": "Auditeur indépendant"
        }
        ],
        "overall_status": "partially_compliant",
        "next_audit_date": "2027-02-01"
    }
    }

    """
    return {
        "ict_service": {
                "id": company.get("id"),
                "name": company.get('name',None),
                "type": company.get('type',None),
                "provider": {
                "name": company.get('name_provider',None),
                "country": company.get('country_provider',None),
                "lei": company.get('lei_provider',None),
                "subcontractors": company.get('subcontractors',[]),
                },
                "criticality": company.get('criticality',None),
                "data_location":company.get('data_location',[]),
                "compliance": {
                "DORA": {
                    "reference": company.get('reference_dora',None),
                    "status": company.get('status_dora',None),
                    "last_review": company.get('last_review_dora',None),
                    "controls": {
                    "ict_risk_management_framework": company.get('ict_risk_management_framework_control',None),
                    "register_of_information_updated": company.get('register_of_information_updated_control',None),
                    "contract_clauses_art_30": {
                        "service_level_descriptions": company.get('service_level_descriptions',None),
                        "audit_and_access_rights": company.get('audit_and_access_rights',None),
                        "exit_strategy_and_transition_period": company.get('exit_strategy_and_transition_period',None),
                        "incident_assistance": company.get('incident_assistance',None)
                    },
                    "incident_reporting_process": company.get('incident_reporting_process',None),
                    "resilience_testing": company.get('resilience_testing',{}),
                    "concentration_risk_assessed": company.get('concentration_risk_assessed',None)
                    }
                },
                "NIS2": {
                    "reference": company.get('reference_nis2'),
                    "status": company.get('status_nis2'),
                    "entity_type": company.get('entity_type',None),
                    "measures": {
                    "risk_analysis_policy": company.get('risk_analysis_policy',None),
                    "incident_handling": company.get('incident_handling',None),
                    "business_continuity_and_backup": company.get('business_continuity_and_backup',None),
                    "supply_chain_security": company.get('supply_chain_security',None),
                    "cryptography_and_encryption": company.get('cryptography_and_encryption',None),
                    "multi_factor_authentication": company.get('multi_factor_authentication',None)
                    },
                    "incident_notification": {
                    "early_warning_hours": company.get('early_warning_hours',None),
                    "incident_notification_hours": company.get('incident_notification_hours',None),
                    "final_report_days": company.get('final_report_days',None)
                    },
                    "actions_required": company.get('actions_required',[])
                },
                "GDPR": {
                    "reference": company.get('reference_gdpr'),
                    "status": company.get('status_gdpr',None),
                    "role": company.get('role',None),
                    "dpa_signed_art_28": company.get('dpa_signed_art_28'),
                    "dpia_completed": company.get('dpia_completed',None),
                    "records_of_processing_art_30": company.get('records_of_processing_art_30',None),
                    "breach_notification_hours": company.get('breach_notification_hours',None),
                    "international_transfers": company.get('international_transfers',{}),
                    "dpo_contact": company.get('dpo_contact',None)
                },
                "DATA_ACT": {
                    "reference": company.get('reference_data_act',None),
                    "status": company.get('status_data_act',None),
                    "cloud_switching_supported": company.get('cloud_switching_supported'),
                    "max_switching_notice_period_days": company.get('max_switching_notice_period_days',None),
                    "egress_fees_waived": company.get('egress_fees_waived',None)
                }
                },
                "certifications": company.get('certifications',[]),
                "overall_status": company.get('overall_status'),
                "next_audit_date": company.get('next_audit_date'),
                }
    }
        

@mcp.resource(
    uri="https://gaia-x.eu/wp-content/uploads/2024/03/Labels-Document_2024_FINAL-V2-1.pdf",
    name="GaiaXLabelCompliance",
    description=(
        "Provides Gaia-X compliance and label requirements for ICT services. "
        "Supports the identification of the applicable Gaia-X certification "
        "level (Standard, Level 1, Level 2, or Level 3) based on submitted "
        "evidence and documentation, covering transparency, data protection, "
        "cybersecurity, interoperability, portability, sustainability, "
        "and European data sovereignty."
    ),
    mime_type="application/pdf",
    tags={"compliance", "gaia-x"},
    meta={"version": "2.1", "team": "infrastructure"},
)
def gaia_x_labels_ictservice() -> str:
    """
    Retrieves the Gaia-X label requirements for ICT services.
    """
    return "ICTService gaia_x labels with details"


if __name__ == "__main__":
    mcp.run()  # stdio by default
