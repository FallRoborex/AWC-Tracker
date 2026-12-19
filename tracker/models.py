from django.conf import settings
from django.db import models
from django.db.models import Q

class Challenge(models.Model):
    name = models.CharField(max_length=256, unique=True)
    forum_url = models.URLField()

    def __str__(self):
        return self.name

class Slot(models.Model):
    challenge = models.ForeignKey(Challenge, on_delete=models.CASCADE, related_name="slots")
    number = models.PositiveBigIntegerField()
    requirement = models.TextField()

    rule = models.JSONField(null=True, blank=True)

    class Meta:
        ordering = ["challenge", "number"]
        constraints = [
            models.UniqueConstraint(
                fields=ordering, name = "unique_slot_number_per_challenge"
            ),
        ]

    def __str__(self):
        return f"{self.challenge} #{self.number}"

class Anime(models.Model):
    anilist_id = models.PositiveBigIntegerField(primary_key=True)
    title = models.CharField(max_length=500)
    format = models.CharField(max_length=20, blank=True)
    episode = models.PositiveBigIntegerField(null=True, blank=True)
    episode_minute = models.PositiveBigIntegerField(null=True, blank=True)

    class Meta:
        verbose_name_plural = "anime"

    def __str__(self):
        return self.title

class JoinedChallenge(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="joined_challenges"
    )

    challenge = models.ForeignKey(Challenge, on_delete=models.PROTECT, related_name="joins")

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "challenge"], name= "unique_challenge_per_user"
                
            ),
        ]


    def __str__(self):
        return f"{self.user} in {self.challenge}"