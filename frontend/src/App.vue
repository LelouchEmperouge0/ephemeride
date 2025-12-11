<template>
  <div id="ephemeride" class="mw-body">
    <h1 class="firstHeading">Éphéméride du {{ jourFrancais }}</h1>

    <div style="text-align: center; margin: 1em 0;">
      <input type="date" :value="dateISO" @change="changerDate" />
    </div>

    <div v-if="erreur" style="color: #d73a49; text-align: center; margin: 2em;">
      {{ erreur }}
    </div>
    <div v-else-if="chargement" style="text-align: center; margin: 2em;">
      Chargement des événements historiques...
    </div>
    <div v-else>
      


<h2 v-if="donnees.events?.length">Événements</h2>
<div v-if="donnees.events?.length" class="section-cards">
  <div v-for="(e, i) in donnees.events" :key="'e'+i" class="event-card">
    <img v-if="e.pages?.[0]?.thumbnail" :src="e.pages[0].thumbnail" class="card-thumb" :alt="e.pages[0].title" />
    <div class="card-content">
      <div class="card-year">{{ e.year }}</div>
      <div class="card-text">{{ e.text }}</div>
      <a v-if="e.pages?.[0]?.wiki_url" :href="e.pages[0].wiki_url" target="_blank" class="card-link">
        Lire sur Wikipédia →
      </a>
    </div>
  </div>
</div>


<h2 v-if="donnees.births?.length">Naissances</h2>
<div v-if="donnees.births?.length" class="section-cards">
  <div v-for="(b, i) in donnees.births" :key="'b'+i" class="event-card">
    <img v-if="b.pages?.[0]?.thumbnail" :src="b.pages[0].thumbnail" class="card-thumb" :alt="b.pages[0].title" />
    <div class="card-content">
      <div class="card-year">{{ b.year }}</div>
      <div class="card-text">{{ b.text }}</div>
      <a v-if="b.pages?.[0]?.wiki_url" :href="b.pages[0].wiki_url" target="_blank" class="card-link">
        Lire sur Wikipédia →
      </a>
    </div>
  </div>
</div>


<h2 v-if="donnees.deaths?.length">Décès</h2>
<div v-if="donnees.deaths?.length" class="section-cards">
  <div v-for="(d, i) in donnees.deaths" :key="'d'+i" class="event-card">
    <img v-if="d.pages?.[0]?.thumbnail" :src="d.pages[0].thumbnail" class="card-thumb" :alt="d.pages[0].title" />
    <div class="card-content">
      <div class="card-year">{{ d.year }}</div>
      <div class="card-text">{{ d.text }}</div>
      <a v-if="d.pages?.[0]?.wiki_url" :href="d.pages[0].wiki_url" target="_blank" class="card-link">
        Lire sur Wikipédia →
      </a>
    </div>
  </div>
</div>

      <div v-if="vide" style="text-align: center; margin: 2em;">
        Aucun événement historique trouvé pour cette date.
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'

export default {
  name: 'App',
  setup() {
    const dateISO = ref('')
    const donnees = ref({})
    const chargement = ref(false)
    const erreur = ref(null)

    const moisNoms = [
      'janvier', 'février', 'mars', 'avril', 'mai', 'juin',
      'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'
    ]

    const jourFrancais = computed(() => {
      const d = new Date(dateISO.value || new Date().toISOString().split('T')[0])
      return `${d.getDate()} ${moisNoms[d.getMonth()]}`
    })

    const vide = computed(() => {
      const d = donnees.value
      return !d.events?.length && !d.births?.length && !d.deaths?.length
    })

    const chargerDonnees = async (mm, dd) => {
      chargement.value = true
      erreur.value = null
      try {
        const reponse = await fetch(`http://127.0.0.1:8000/api/onthisday/${mm}/${dd}`)
        const json = await reponse.json()
        if (json.error) {
          erreur.value = json.error
        } else {
          donnees.value = json
        }
      } catch (e) {
        erreur.value = "Impossible de contacter le serveur. Vérifie que le backend Python est lancé."
        console.error(e)
      } finally {
        chargement.value = false
      }
    }

    const changerDate = (e) => {
      const d = new Date(e.target.value)
      const mm = d.getMonth() + 1
      const dd = d.getDate()
      dateISO.value = e.target.value
      chargerDonnees(mm, dd)
    }

    
    onMounted(() => {
      const aujourd = new Date()
      const mm = aujourd.getMonth() + 1
      const dd = aujourd.getDate()
      dateISO.value = aujourd.toISOString().split('T')[0]
      chargerDonnees(mm, dd)
    })

    return {
      dateISO,
      donnees,
      chargement,
      erreur,
      vide,
      jourFrancais,
      changerDate
    }
  }
}
</script>

<style>

#ephemeride {
  max-width: 850px;
  margin: 0 auto;
  padding: 1em;
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', sans-serif;
  font-size: 14pt;
  line-height: 1.5;
  color: #202122;
  background: white;
}

.firstHeading {
  font-size: 22pt;
  font-weight: bold;
  margin: 0.5em 0;
  padding-bottom: 0.17em;
  border-bottom: 1px solid #a2a9b1;
}

h2 {
  font-size: 16pt;
  font-weight: bold;
  margin: 1.2em 0 0.5em;
  background-color: #eaecf0;
  padding: 0.2em 0.4em;
  border-radius: 2px;
}

.section-list {
  padding-left: 1.6em;
  margin: 0.5em 0 1.5em;
}

.section-list li {
  margin-bottom: 0.4em;
}

input[type="date"] {
  padding: 0.3em 0.5em;
  font-size: 14pt;
  border: 1px solid #a2a9b1;
  border-radius: 2px;
  background: white;
}
.section-cards {
  margin: 1em 0 2em;
}

.event-card {
  display: flex;
  gap: 1em;
  padding: 1em;
  margin-bottom: 1em;
  border: 1px solid #eaecf0;
  border-radius: 6px;
  background: #f8f9fa;
  transition: border-color 0.2s;
}

.event-card:hover {
  border-color: #a2a9b1;
}

.card-thumb {
  width: 80px;
  height: 80px;
  object-fit: cover;
  border-radius: 4px;
  flex-shrink: 0;
}

.card-content {
  flex: 1;
}

.card-year {
  font-weight: bold;
  color: #0645ad;
  margin-bottom: 0.3em;
  font-size: 15pt;
}

.card-text {
  margin-bottom: 0.5em;
  line-height: 1.5;
}

.card-link {
  color: #0645ad;
  text-decoration: none;
  font-size: 0.95em;
  font-weight: bold;
}

.card-link:hover {
  text-decoration: underline;
}
</style>