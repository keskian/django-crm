from django.db import models


class Contact(models.Model):
    ROLE_CHOICES = [
        ('decision_maker', 'Päätöksentekijä'),
        ('influencer', 'Vaikuttaja'),
        ('partner', 'Kumppani'),
    ]
    first_name = models.CharField(max_length=100, verbose_name="Etunimi")
    last_name = models.CharField(max_length=100, verbose_name="Sukunimi")
    company = models.CharField(max_length=200, verbose_name="Yritys")
    title = models.CharField(max_length=200, blank=True, verbose_name="Titteli")
    email = models.EmailField(blank=True, verbose_name="Sähköposti")
    phone = models.CharField(max_length=30, blank=True, verbose_name="Puhelin")
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='decision_maker', verbose_name="Rooli")
    notes = models.TextField(blank=True, verbose_name="Muistiinpanot")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} / {self.company}"

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    class Meta:
        verbose_name = "Kontakti"
        verbose_name_plural = "Kontaktit"
        ordering = ['last_name']


class Lead(models.Model):
    STAGE_CHOICES = [
        ('new', 'Uusi liidi'),
        ('contacted', 'Yhteydenotto tehty'),
        ('qualified', 'Kvalifioitu'),
        ('proposal', 'Tarjous lähetetty'),
        ('negotiation', 'Neuvottelu'),
        ('won', 'Voitettu ✓'),
        ('lost', 'Hävitty'),
    ]
    SOURCE_CHOICES = [
        ('linkedin', 'LinkedIn'),
        ('referral', 'Suositus'),
        ('event', 'Tapahtuma'),
        ('cold_outreach', 'Kylmäkontaktointi'),
        ('inbound', 'Inbound'),
        ('other', 'Muu'),
    ]
    SERVICE_CHOICES = [
        ('ai_training', 'AI-koulutus'),
        ('ai_consulting', 'AI-konsultointi'),
        ('maturity_assessment', 'AI-kypsyysarviointi'),
        ('workshop', 'Workshop'),
        ('custom', 'Räätälöity'),
    ]

    contact = models.ForeignKey(Contact, on_delete=models.CASCADE, related_name='leads', verbose_name="Kontakti")
    title = models.CharField(max_length=300, verbose_name="Liidin otsikko")
    service_type = models.CharField(max_length=30, choices=SERVICE_CHOICES, verbose_name="Palvelutyyppi")
    stage = models.CharField(max_length=20, choices=STAGE_CHOICES, default='new', verbose_name="Vaihe")
    source = models.CharField(max_length=20, choices=SOURCE_CHOICES, default='linkedin', verbose_name="Lähde")
    estimated_value_eur = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name="Arvioitu arvo (€)")
    probability_pct = models.IntegerField(default=20, verbose_name="Todennäköisyys (%)")
    next_action = models.CharField(max_length=300, blank=True, verbose_name="Seuraava toimenpide")
    next_action_date = models.DateField(null=True, blank=True, verbose_name="Toimenpidepäivä")
    notes = models.TextField(blank=True, verbose_name="Muistiinpanot")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} – {self.contact.company}"

    @property
    def weighted_value(self):
        if self.estimated_value_eur:
            return float(self.estimated_value_eur) * self.probability_pct / 100
        return 0

    class Meta:
        verbose_name = "Liidi"
        verbose_name_plural = "Liidit"
        ordering = ['-created_at']


class Activity(models.Model):
    TYPE_CHOICES = [
        ('call', 'Puhelu'),
        ('email', 'Sähköposti'),
        ('meeting', 'Tapaaminen'),
        ('demo', 'Demo'),
        ('proposal', 'Tarjous'),
        ('note', 'Muistiinpano'),
    ]
    lead = models.ForeignKey(Lead, on_delete=models.CASCADE, related_name='activities', verbose_name="Liidi")
    activity_type = models.CharField(max_length=20, choices=TYPE_CHOICES, verbose_name="Tyyppi")
    description = models.TextField(verbose_name="Kuvaus")
    date = models.DateField(verbose_name="Päivämäärä")

    def __str__(self):
        return f"{self.get_activity_type_display()} – {self.lead.title}"

    class Meta:
        verbose_name = "Aktiviteetti"
        verbose_name_plural = "Aktiviteetit"
        ordering = ['-date']
