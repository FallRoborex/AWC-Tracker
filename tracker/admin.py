from django.contrib import admin

from .models import Anime, Challenge, JoinedChallenge, Pick, Slot

class SlotInLine(admin.TabularInline):
    model = Slot
    extra = 1

@admin.register(Challenge)
class ChallengeAdmin(admin.ModelAdmin):
    list_display = ["name", "forum_url"]
    inlines = [SlotInLine]

@admin.register(Anime)
class AnimeAdmin(admin.ModelAdmin):
    list_display = ["title", "anilist_id", "format"]
    search_fields = ["title"]

@admin.register(JoinedChallenge)
class JoinChallengeAdmin(admin.ModelAdmin):
    list_display = ["user", "challenge"]

@admin.register(Pick)
class PickAdmin(admin.ModelAdmin):
    list_display = ["joined_challenge", "slot", "anime", "status", "is_current"]
    list_filter = ["status", "is_current"]
