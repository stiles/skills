---
name: "family-context"
description: "Background on Matt's family — three kids, custody schedule, weekly pickups, activity locations, extended family, friends, and recurring venues — for generating personalized calendar digests and coordinating logistics."
---

# Family Context

## Purpose

Use this background whenever summarizing calendars, planning weekends, or
coordinating pickups, dropoffs, and activities for Matt's family. It turns a
bare list of calendar events into a digest that knows which kid is which,
who has custody when, where things actually are, and who the recurring names
on the calendar refer to.

## How to use

- When building a calendar digest, cross-reference each event against the
  children, custody schedule, recurring pickups, locations, people, and
  event notes below.
- Resolve ambiguous event titles with the `event_notes` patterns (e.g.
  "Math Tutoring for Girls" means Isabel + Luna at Elise's house, not Eva;
  "matty pick up ..." means dad is doing the pickup).
- Use the known-locations addresses when an event names a venue without an
  address.
- Custody: dad (Matt) has the girls Friday 5pm through Monday morning
  school drop-off; mom (Elise) has them Monday after school through Friday
  5pm. They often share events across the boundary to coordinate logistics.
- Matt also does weekly 1:1 time with each child during mom's custody
  (see `recurring_pickups`).
- The shared family calendar (`evahustiles@gmail.com`, readable from Matt's
  Google account) is the source of truth for kid logistics; Elise is its
  main author.

## Source & freshness

Core family facts were written by Matt (Sep 2026). The `calendar_derived`
sections below were inferred from the shared family calendar
(`evahustiles@gmail.com`) covering **March 12 – September 12, 2026**
(416 events). Treat inferred entries as working context, not verified fact —
flag anything that looks off rather than asserting it.

## Family data

```yaml
children:
  - name: Eva Hu-Stiles
    nickname: Eva
    age: 13
    birthday: 2012-09-22
    school: Mark Twain Middle School
    school_address: 2224 Walgrove Ave, Los Angeles, CA 90066
    grade: 7th
    activities:
      - type: club_sports
        team: Sunshine South Bay
        sport: volleyball
        position: middle blocker
        details: >
          Practices at American Martyrs Gym and Manhattan Beach Middle
          School; beach plyos at Dockweiler Beach. Tournaments include
          Coastal Combine, Regionals (Reno), SCSN Championships, STL Open
          qualifier (traveled with Elise), Nationals tune-up events.
          Pre-tryout clinics at JAMS.
      - type: school_sports
        team: Mark Twain White
        sport: volleyball
        details: >
          Fall 2026 game schedule on Matt's calendar (Sep 22 – Nov 5),
          home games at Mark Twain, away at St. Paul the Apostle, Culver
          City Middle School, Lincoln Middle School (1501 California Ave,
          Santa Monica).
      - type: dance
        company: On The Edge
        location: Culver City
      - type: language
        program: Mandarin Lab
        location: Enter Martial Arts, 12932 Venice Blvd, Los Angeles, CA 90066
        pickup: "5:30 pm"
      - type: health
        provider: Del Rey Optometry at the Marina (formerly Marina Del Rey Optometry)
        address: 4266 Lincoln Blvd, Marina Del Rey
        note: eye doctor after school

  - name: Isabel Hu-Stiles
    nickname: Isa
    age: 11
    birthday: 2015-07-09
    school: Braddock Drive Elementary School
    school_address: 2224 Walgrove Ave, Los Angeles, CA 90066
    grade: 5th
    activities:
      - type: dance
        company: On The Edge
        location: Culver City
        details: >
          Dance company; ballet/acro, jazz/contemporary, Company classes.
          Spring Concert and recitals. Pool party hosted by Kim, Robert &
          Erin, 13161 Psomas Way, Los Angeles, CA 90066, (310) 403-4002.
      - type: dance
        team: Mark Twain Dance Team
        note: school dance team (separate from OTE)
      - type: theater
        company: Upstage
        location: Culver City
        details: classes and shows (e.g. Matilda)
      - type: academics
        details: math tutoring with Luna ("Math Tutoring for Girls", at Elise's);
          math and Mandarin assessments at Mark Twain
      - type: camp
        program: Pali 5th Grade Overnight Camp

  - name: Luna Hu-Stiles
    nickname: Luna
    age: 9
    birthday: 2017-04-07
    school: Braddock Drive Elementary School
    school_address: 4711 Inglewood Blvd, Culver City, CA 90230
    grade: 3rd
    activities:
      - type: club_sports
        team: Oh Cheeky Football Club
        age_group: "2017"
        sport: soccer
        position: left back
        details: >
          Practices at Cornerstone Church Westchester; call times at
          El Segundo Middle School; games at Magruder Middle School;
          fall training camp at Wiseburn sports complex; Coach Andrae camp.
      - type: recreational_sports
        program: GPLA Volleyball
        details: >
          Practices (carpool with Stella); games at Westchester
          Recreation Center; picture day; end-of-season potluck and team
          bonding pool party.
      - type: recreational_sports
        program: Flag football clinic
        location: Playa Vista Sports Park, 13150 W Bluff Creek Drive, Playa Vista, CA 90094
      - type: theater
        company: Upstage
        location: Culver City
        details: classes and shows (e.g. Matilda, Finding Nemo)

custody:
  schedule:
    mom: "Monday after school through Friday at 5pm"
    dad: "Friday at 5pm through Monday morning school drop-off"
  notes: >
    We often share events during the week and weekends because there are
    three kids and we need help coordinating logistics.

parents:
  - name: Matty
    role: dad
    email: mattstiles@gmail.com
    address: "12600 Braddock Dr, Los Angeles, CA 90066"
    note: >
      Does pickups tagged "matty pick up ..." on the family calendar
      (e.g. "matty pick up isa and eva", "matty pick up eva from
      volleyball 8pm").
  - name: Elise
    role: mom
    email: elisehu@gmail.com
    address: "12312 Allin St, Culver City, CA 90230"
    note: main author of the shared family calendar

helpers:
  - name: Ling Ling
    role: mom's helper
    helps_with: pickups, childcare, meals
    address: "12312 Allin St, Culver City, CA 90230"
    note: family calendar marks "Ling Ling Off" days
  - name: Mei
    role: pickup helper (per family calendar)
    note: "mei will pick up and take them -- send money with Luna"

extended_family:
  - name: Baba
    note: >
      Appears on family calendar ("Isa + Baba Dodgers Game", "Baba's
      Birthday"); likely a grandfather on the Chinese side.
  - name: Opa
    note: >
      Appears on family calendar ("call opa - his birthday!"); likely a
      grandfather on Matt's side.

other_contacts:
  - email: rob@stationb.com
    note: >
      Attendee on several family-calendar events (practices, Isa's
      birthday dinner, camp dropoffs, OTE drops). Relationship unknown —
      do not guess.
  - name: Kim, Robert & Erin
    phone: (310) 403-4002
    address: 13161 Psomas Way, Los Angeles, CA 90066
    note: hosted the OTE dance pool party
  - name: Coach Andrae
    note: ran a camp Luna attended

friends_of_kids:
  # Names recurring on the family calendar (play dates, parties, carpools)
  - Riley      # play dates, birthday party at reDiscover Center
  - McKenzie   # birthday party (Eva)
  - Nia        # Eva gets rides to/from Nia's house
  - Stella     # carpool for GPLA volleyball; game pickup
  - Yani       # birthday, former helper, now lives in Indonesia and Taiwan
  - Avery      # birthday party (Luna)
  - Kayla Lumpkin  # birthday party at Newsong LA Church
  - Mila Berger    # Bat Mitzvah, Jun 6 2026, Leo Baeck Temple; after-party at The Crow
  - Ethan Xiaolong # Bar Mitzvah, Temple Emanuel of Beverly Hills
  - Marlo       # Bat Mitzvah: ceremony + sunset celebration on Fantasea Yachts 'Dandeana'
  - Milena      # birthday party (Isa)
  - Olive       # "Olive's House, 6355 W 80th St, Los Angeles, CA 90045"
  - Sydney      # hangouts, cooking camp with Luna
  - Kair        # carpool ("ride with kair there, elise pickup 4:30")
  - Lena        # "eva beach date with lena"
  - Jojo        # birthday (Eva)

# Matt's weekly 1:1 time with each child (during mom's custody)
recurring_pickups:
  - day: monday
    child: Luna
    pickup_time: "2:30 pm"
    pickup_from: school
    dropoff_time: "4:30 pm"
    dropoff_to: "Elise's house"
    assigned: dad
    note: "On school holidays, Matt keeps all girls until noon"

  - day: tuesday
    child: Isa
    pickup_time: "2:30 pm"
    pickup_from: school
    dropoff_time: "4:00 pm"
    dropoff_to: "On The Edge dance"
    evening_pickup_time: "6:00 pm"
    evening_pickup_from: "On The Edge dance"
    assigned: dad

  - day: wednesday
    child: Eva
    pickup_time: "2:30 pm"
    pickup_from: school
    dropoff_time: "4:00 pm"
    dropoff_to: "Elise's house"
    evening_pickup_time: "8:00 pm"
    evening_pickup_from: volleyball
    assigned: dad

# Known locations with addresses (calendar-verified where noted)
locations:
  schools:
    - name: Mark Twain Middle School
      address: 2224 Walgrove Ave, Los Angeles, CA 90066
      note: Eva's school; home games for Mark Twain White volleyball
    - name: Braddock Drive Elementary School and Gifted Magnet
      address: 4711 Inglewood Blvd, Culver City, CA 90230
      note: Isa's and Luna's school (per family calendar)
    - name: Marina Del Rey Middle School
      address: 12500 Braddock Dr, Los Angeles, CA 90066
    - name: El Segundo Middle School
      address: 332 Center St, El Segundo, CA 90245
      note: Luna soccer call time
    - name: Magruder Middle School
      address: 4100 W 185th St, Torrance, CA 90504
      note: Luna soccer games; Oh Cheeky games
    - name: Lincoln Middle School
      address: 1501 California Ave, Santa Monica, CA 90403
      note: Eva's away volleyball game Oct 23, 2026
    - name: Culver City Middle School
      note: Eva's away volleyball game Oct 1, 2026 (address not on calendar)
    - name: St. Paul the Apostle School
      note: Eva's away volleyball game Sep 22, 2026 (address not on calendar)
    - name: Manhattan Beach Middle School
      address: 1501 N Redondo Ave, Manhattan Beach, CA 90266
      note: volleyball gym
  activities:
    - name: On The Edge
      address: "5563 Sepulveda Blvd, Culver City, CA 90230"
      activity_type: "dance"
      note: also listed as "On The Edge Dance Studio, Unit D"
    - name: The House (volleyball)
      address: "14011 Normandie Ave, Gardena, CA 90249"
      activity_type: "volleyball"
    - name: American Martyrs Gym
      address: "701 15th St, Manhattan Beach, CA 90266"
      activity_type: "volleyball"
      note: Sunshine South Bay practices
    - name: Cornerstone Church Westchester
      address: 8540 S La Tijera Blvd, Los Angeles, CA 90045
      note: Luna Oh Cheeky practices; Luna soccer practices
    - name: Dockweiler Beach
      address: 12000 Vista Del Mar, Playa Del Rey, CA 90293
      note: Sunshine beach plyos
    - name: Westchester Recreation Center
      address: 7000 W Manchester Ave, Los Angeles, CA 90045
      note: Luna GPLA volleyball games
    - name: Playa Vista Sports Park
      address: 13150 W Bluff Creek Drive, Playa Vista, CA 90094
      note: Luna flag football clinic
    - name: Wiseburn sports complex
      note: Luna soccer fall training camp (no address on calendar)
    - name: Washington Park
      address: 1510 E Maple Ave, El Segundo, CA 90245
    - name: Culver City Football Club
      activity_type: "soccer"
      address: "555 Maple Ave, Torrance, CA 90503"
    - name: El Marino
      aliases: ["el marino", "El Marino"]
      address: "El Marino Elementary School, 11450 Port Rd, Culver City, CA 90230"
      activity_type: "soccer"
      child: Luna
      note: "Turf shoes only!"
    - name: Upstage (theater)
      address: 4711 Inglewood Blvd, Culver City, CA 90230
      activity_type: "theater"
    - name: Enter Martial Arts
      address: 12932 Venice Blvd, Los Angeles, CA 90066
      note: hosts Eva's Mandarin Lab (pickup 5:30 pm)
    - name: St. Augustine Catholic Church
      address: 3850 Jasmine Ave, Culver City, CA 90232
      note: cooking camp dropoff
    - name: Newsong LA Church
      address: 5875 Green Valley Cir, Culver City, CA 90230
    - name: Leo Baeck Temple
      address: 1300 N Sepulveda Blvd, Los Angeles, CA 90049
      note: Mila Berger's Bat Mitzvah
    - name: Temple Emanuel of Beverly Hills
      address: 300 N Clark Dr, Beverly Hills, CA 90211
      note: Ethan Xiaolong's Bar Mitzvah
    - name: The Crow
      note: Mila's Bat Mitzvah after-party venue (no address on calendar)
    - name: reDiscover Center
      address: 12958 W Washington Blvd, Los Angeles, CA 90066
      note: Riley's birthday party
    - name: Clover Park
      address: 2600 Ocean Park Blvd, Santa Monica, CA 90405
      note: back-to-school gathering
    - name: Del Rey Lagoon
      address: 6660 Esplanade, Playa Del Rey, CA 90293
    - name: Del Rey Optometry at the Marina (formerly Marina Del Rey Optometry)
      address: 4266 Lincoln Blvd, Marina Del Rey
      note: Eva's eye doctor
    - name: Cal State Long Beach
      address: 1250 N Bellflower Blvd, Long Beach, CA 90840
    - name: Dodger Stadium
      address: 1000 Vin Scully Ave, Los Angeles, CA 90012
    - name: Lucky Strike
      address: 8731 Lincoln Blvd
  other_addresses_on_calendar:
    # Addresses appearing on events without a named venue; kept for reference
    - 12300 Bluff Creek Dr, Playa Vista, CA 90094
    - 5249 Sepulveda Boulevard, Culver City, CA 90230
    - 4215 Admirality Way Dock E3000, Marina del Rey, CA 90292
    - 1625 E Palm Ave, El Segundo, CA
    - 20818 Dalton Ave, Torrance, CA
    - 4037 Tivoli Ave, Los Angeles, CA
    - 200 S. La Brea Ave, 2nd Floor, Los Angeles, CA 90036
    - 6355 W 80th St, Los Angeles, CA 90045  # Olive's House
    - 13161 Psomas Way, Los Angeles, CA 90066  # OTE pool party (Kim, Robert & Erin)

# Event-specific notes (for events with non-obvious participants or locations)
event_notes:
  - pattern: "Math Tutoring for Girls"
    children: [Isabel, Luna]  # Eva is not included
    location: "Elise's house"
    address: "12312 Allin St, Culver City, CA 90230"
  - pattern: "Haircut"
    children: [Isabel, Luna, Isa]  # Eva is not included
    location: "K-town"
    address: "Kurve, 2950 Wilshire Blvd #A, Los Angeles, CA 90010"
  - pattern: "matty pick up"
    meaning: dad (Matt) is doing the pickup/dropoff
  - pattern: "girls dropoffs"
    meaning: routine kid dropoff (check description for details)
  - pattern: "NO SCHOOL"
    meaning: school holiday — custody note says Matt keeps all girls until noon
  - pattern: "Ling Ling Off"
    meaning: mom's helper is off; plan pickup coverage
  - pattern: "Oh Cheeky"
    child: Luna
    location: Cornerstone Church Westchester
    note: wear turf shoes or sneakers
  - pattern: "Sunshine"
    child: Eva
    note: club volleyball (Sunshine South Bay); beach sessions at Dockweiler

# Notable trips and one-offs from the calendar window
trips:
  - Eva in Peru (trip)
  - Elise and Eva in STL for volleyball Open qualifier
  - Eva volleyball Regionals in Reno
  - Girls at Camp Whittle (camp)
  - Isa: Pali 5th Grade Overnight Camp

# Add notes about recurring events, carpool arrangements, etc.
notes: []
```
