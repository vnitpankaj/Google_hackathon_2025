import json
import os

def create_sample_rental_laws_data():
    """Create sample rental law data for testing"""
    
    sample_data = {
        "California": {
            "state": "California",
            "laws": [
                {
                    "topic": "Security Deposits",
                    "content": "In California, security deposits are limited to 2 months' rent for unfurnished units and 3 months' rent for furnished units. Landlords must return the deposit within 21 days of the tenant moving out, with an itemized statement of deductions. Interest must be paid on security deposits held for more than one year.",
                    "state": "California"
                },
                {
                    "topic": "Rent Control",
                    "content": "California has statewide rent control under AB 1482. Rent increases are limited to 5% plus inflation (capped at 10% total) for buildings older than 15 years. Local rent control ordinances may provide additional protections. Tenants must receive 60 days notice for rent increases over 10%.",
                    "state": "California"
                },
                {
                    "topic": "Eviction Notice",
                    "content": "California requires specific notice periods for evictions: 3 days for non-payment of rent, 30 days for month-to-month tenancies, and 60 days for tenancies of more than one year. Landlords must provide written notice and cannot evict without just cause in rent-controlled areas.",
                    "state": "California"
                },
                {
                    "topic": "Habitability",
                    "content": "Landlords in California must maintain habitable premises including working plumbing, heating, electrical systems, and weather protection. Tenants can withhold rent or repair and deduct for habitability issues. Landlords must make repairs within 30 days of receiving written notice.",
                    "state": "California"
                },
                {
                    "topic": "Entry Rights",
                    "content": "Landlords must provide 24 hours written notice before entering the rental unit, except in emergencies. Entry is allowed for repairs, inspections, and showing the unit to prospective tenants or buyers. Tenants have the right to quiet enjoyment of their home.",
                    "state": "California"
                }
            ],
            "source_url": "https://www.rentecdirect.com/blog/california-landlord-tenant-laws/",
            "extracted_at": "2024-01-01 12:00:00"
        },
        "Washington": {
            "state": "Washington",
            "laws": [
                {
                    "topic": "Security Deposits",
                    "content": "Washington law does not limit the amount of security deposits, but they must be reasonable. Landlords must return deposits within 21 days of lease termination with an itemized statement of deductions. Deposits must be held in a trust account and cannot be commingled with other funds.",
                    "state": "Washington"
                },
                {
                    "topic": "Rent Control",
                    "content": "Washington does not have statewide rent control, but some cities like Seattle have local rent control ordinances. Landlords must provide 60 days notice for rent increases of 10% or more. Rent increases cannot be retaliatory or discriminatory.",
                    "state": "Washington"
                },
                {
                    "topic": "Eviction Notice",
                    "content": "Washington requires 3 days notice for non-payment of rent, 20 days for month-to-month tenancies, and 60 days for tenancies of more than one year. Landlords must provide written notice and follow proper court procedures for evictions.",
                    "state": "Washington"
                },
                {
                    "topic": "Repairs and Maintenance",
                    "content": "Landlords must maintain the premises in habitable condition. Tenants can give written notice of needed repairs and may be able to withhold rent or repair and deduct if landlords fail to make necessary repairs within a reasonable time.",
                    "state": "Washington"
                },
                {
                    "topic": "Entry and Privacy",
                    "content": "Landlords must provide 48 hours notice before entering the rental unit, except in emergencies. Entry is allowed for repairs, inspections, and showing the unit. Tenants have the right to quiet enjoyment and privacy.",
                    "state": "Washington"
                }
            ],
            "source_url": "https://www.rentecdirect.com/blog/california-landlord-tenant-laws/",
            "extracted_at": "2024-01-01 12:00:00"
        },
        "Texas": {
            "state": "Texas",
            "laws": [
                {
                    "topic": "Security Deposits",
                    "content": "Texas does not limit security deposit amounts, but they must be reasonable. Landlords must return deposits within 30 days of lease termination with an itemized statement of deductions. Deposits must be held in a trust account and cannot be used for normal wear and tear.",
                    "state": "Texas"
                },
                {
                    "topic": "Rent Control",
                    "content": "Texas prohibits rent control at the state level. Cities cannot enact rent control ordinances. Landlords can increase rent with proper notice, typically 30 days for month-to-month tenancies. Rent increases cannot be retaliatory.",
                    "state": "Texas"
                },
                {
                    "topic": "Eviction Process",
                    "content": "Texas has a relatively quick eviction process. Landlords can give 3 days notice for non-payment of rent. For other violations, notice periods vary. Evictions must go through the justice court system and cannot be self-help evictions.",
                    "state": "Texas"
                },
                {
                    "topic": "Landlord Obligations",
                    "content": "Landlords must provide habitable premises with working utilities, heating, and air conditioning. They must make repairs within a reasonable time after receiving written notice. Tenants can repair and deduct for certain issues.",
                    "state": "Texas"
                },
                {
                    "topic": "Tenant Rights",
                    "content": "Tenants have the right to quiet enjoyment, privacy, and habitable premises. Landlords must provide 24 hours notice before entering, except in emergencies. Tenants can withhold rent for habitability issues in some circumstances.",
                    "state": "Texas"
                }
            ],
            "source_url": "https://www.rentecdirect.com/blog/california-landlord-tenant-laws/",
            "extracted_at": "2024-01-01 12:00:00"
        }
    }
    
    return sample_data

def save_sample_data():
    """Save sample data to JSON file"""
    data = create_sample_rental_laws_data()
    
    with open("rental_laws_data.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print("✅ Sample rental law data created successfully!")
    print(f"📁 Saved to: rental_laws_data.json")
    print(f"📊 Total states: {len(data)}")
    
    for state, state_data in data.items():
        print(f"   {state}: {len(state_data['laws'])} law sections")

if __name__ == "__main__":
    save_sample_data() 