from project.campaigns.base_campaign import BaseCampaign
from project.campaigns.high_budget_campaign import HighBudgetCampaign
from project.campaigns.low_budget_campaign import LowBudgetCampaign
from project.influencers.base_influencer import BaseInfluencer
from project.influencers.premium_influencer import PremiumInfluencer
from project.influencers.standard_influencer import StandardInfluencer


class InfluencerManagerApp:
    VALID_INFLUENCER_TYPE = {"PremiumInfluencer":PremiumInfluencer,
                             "StandardInfluencer":StandardInfluencer}

    VALID_CAMPAIGNS = {"HighBudgetCampaign": HighBudgetCampaign,
                       "LowBudgetCampaign": LowBudgetCampaign}


    def __init__(self):
        self.influencers: list[BaseInfluencer] = []
        self.campaigns: list[BaseCampaign] = []

    @staticmethod
    def search_for_object(collection:list[BaseInfluencer |BaseCampaign], object_attribute, value)->BaseInfluencer |BaseCampaign | None:
        return next((o for o in collection if getattr(o, object_attribute) == value),None)


    def register_influencer(self,influencer_type: str, username: str, followers: int, engagement_rate: float)->str:
        if influencer_type not in self.VALID_INFLUENCER_TYPE:
            return f"{influencer_type} is not an allowed influencer type."
        if self.search_for_object(self.influencers, "username", username):
            return f"{username} is already registered."
        new_influencer =  self.VALID_INFLUENCER_TYPE[influencer_type](username, followers, engagement_rate)
        self.influencers.append(new_influencer)
        return f"{username} is successfully registered as a {influencer_type}."


    def create_campaign(self,campaign_type: str, campaign_id: int, brand: str, required_engagement: float)->str:
        if campaign_type not in self.VALID_CAMPAIGNS:
            return f"{campaign_type} is not a valid campaign type."
        if self.search_for_object(self.campaigns, "campaign_id", campaign_id):
            return f"Campaign ID {campaign_id} has already been created."
        new_campaign = self.VALID_CAMPAIGNS[campaign_type](campaign_id, brand, required_engagement)
        self.campaigns.append(new_campaign)
        return f"Campaign ID {campaign_id} for {brand} is successfully created as a {campaign_type}."


    def participate_in_campaign(self,influencer_username: str, campaign_id: int)->str|None:
        current_influencer: BaseInfluencer = self.search_for_object(self.influencers, "username", influencer_username)
        if current_influencer is None:
            return f"Influencer '{influencer_username}' not found."
        current_campaign: BaseCampaign = self.search_for_object(self.campaigns, "campaign_id", campaign_id)
        if current_campaign is None:
            return f"Campaign with ID {campaign_id} not found."
        if not current_campaign.check_eligibility(current_influencer.engagement_rate):
            return f"Influencer '{influencer_username}' does not meet the eligibility criteria for the campaign with ID {campaign_id}."
        current_payment = current_influencer.calculate_payment(current_campaign)
        if current_payment > 0.0:
            current_campaign.approved_influencers.append(current_influencer)
            current_campaign.budget -= current_payment
            current_influencer.campaigns_participated.append(current_campaign)
            return f"Influencer '{influencer_username}' has successfully participated in the campaign with ID {campaign_id}."
        return None


    def calculate_total_reached_followers(self):
        result = {}
        for influencer in self.influencers:
            for campaign in influencer.campaigns_participated:
                reached_followers = influencer.reached_followers(type(campaign).__name__)
                if len(campaign.approved_influencers) > 0:
                    result[campaign] = result.get(campaign,0) + reached_followers
        return result


    def influencer_campaign_report(self, username: str):
        current_influencer = self.search_for_object(self.influencers, "username", username)
        return current_influencer.display_campaigns_participated()


    def campaign_statistics(self):
        result = ["$$ Campaign Statistics $$"]
        campaigns_follower_report = self.calculate_total_reached_followers()
        sorted_campaigns = sorted(self.campaigns, key= lambda c: (len(c.approved_influencers), -c.budget))
        for campaign in sorted_campaigns:
            total_reached_followers = campaigns_follower_report.get(campaign, 0)
            result.append(f"  * Brand: {campaign.brand}, Total influencers: {len(campaign.approved_influencers)},"
                          f" Total budget: ${campaign.budget:.2f}, Total reached followers: {total_reached_followers}")

        return "\n".join(result)




















