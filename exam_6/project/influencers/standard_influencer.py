from project.campaigns.base_campaign import BaseCampaign
from project.influencers.base_influencer import BaseInfluencer


class StandardInfluencer(BaseInfluencer):
    INITIAL_PAYMENT_PERCENTAGE = 45 #percentage



    def calculate_payment(self,campaign: BaseCampaign):
        return campaign.budget * (self.INITIAL_PAYMENT_PERCENTAGE /100)


    def reached_followers(self, campaign_type: str):
        campaign_type_collection = {"HighBudgetCampaign": (self.followers * self.engagement_rate) *1.2,
                         "LowBudgetCampaign": (self.followers * self.engagement_rate) * 0.9}

        return int(campaign_type_collection[campaign_type])
