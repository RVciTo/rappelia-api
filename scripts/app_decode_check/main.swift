import Foundation
let path = CommandLine.arguments[1]
let data = try! Data(contentsOf: URL(fileURLWithPath: path))
// 1. Explore path: SampleDeckService decodes [SampleDeck] in one go.
let decks = try JSONDecoder().decode([SampleDeck].self, from: data)
guard let d = decks.first(where: { $0.stableId == "ai_literacy_course" }) else { fatalError("deck missing") }
print("Explore decode OK: \(decks.count) decks; ai_literacy_course: \(d.cards.count) cards, \(d.sampleIdeas.count) ideas, name=\(d.name), category=\(d.category), difficulty=\(d.difficulty)")
let maxLink = d.sampleIdeas.flatMap { $0.linkedCardIndices }.max() ?? -1
print("ideas with links: \(d.sampleIdeas.filter{ !$0.linkedCardIndices.isEmpty }.count)/\(d.sampleIdeas.count), max index \(maxLink) < \(d.cards.count): \(maxLink < d.cards.count)")
print("externalLinkURL set on all ideas: \(d.sampleIdeas.allSatisfy { $0.externalLinkURL != nil }), videoURL nil on all: \(d.sampleIdeas.allSatisfy { $0.videoURL == nil })")
print("hints present: \(d.cards.filter { $0.hint != nil }.count)/\(d.cards.count)")
// 2. File-import path: the same card and idea objects through CardExport / StudyIdeaExport.
let raw = try JSONSerialization.jsonObject(with: data) as! [[String: Any]]
let deckObj = raw.first { ($0["stableId"] as? String) == "ai_literacy_course" }!
let cardsData = try JSONSerialization.data(withJSONObject: deckObj["cards"]!)
let ideasData = try JSONSerialization.data(withJSONObject: deckObj["sampleIdeas"]!)
let ce = try JSONDecoder().decode([CardExport].self, from: cardsData)
let ie = try JSONDecoder().decode([StudyIdeaExport].self, from: ideasData)
print("CardExport decode OK: \(ce.count) cards, referenceLink on \(ce.filter { $0.referenceLink != nil }.count)")
print("StudyIdeaExport decode OK: \(ie.count) ideas, externalLinkURL on \(ie.filter { $0.externalLinkURL != nil }.count)")
// 3. Chaptered decks: every card and note points to a chapter of its deck.
for deck in decks where !deck.chapters.isEmpty {
    let ids = Set(deck.chapters.map(\.id))
    let orphans = deck.cards.filter { !ids.contains($0.chapterId ?? "") }.count + deck.sampleIdeas.filter { !ids.contains($0.chapterId ?? "") }.count
    print("chapters \(deck.stableId): \(deck.chapters.count) chapters, \(deck.cards.count) cards, min \(deck.minAppVersion ?? "-"), orphans \(orphans)")
}
// 4. What each app version sees: 2.4.x filters by isActive and minAppVersion only (the app's own isAvailable);
// 2.5.0 also hides a deck whose maxAppVersion is below it (read from the raw JSON: 2.4.x models have no such key).
let maxVersions = raw.map { $0["maxAppVersion"] as? String }
for version in ["2.4.2", "2.5.0"] {
    let seen = decks.enumerated().filter { i, deck in
        guard deck.isActive, deck.isAvailable(inAppVersion: version) else { return false }
        if version.hasPrefix("2.4") { return true }
        guard let max = maxVersions[i] else { return true }
        return version.compare(max, options: .numeric) != .orderedDescending
    }.map { $0.element }
    let ids = seen.map(\.stableId)
    let repeated = Dictionary(grouping: ids, by: { $0 }).filter { $0.value.count > 1 }.keys.sorted()
    for course in ["ai_literacy_course", "ai_literacy_course_fr"] {
        let c = seen.filter { $0.stableId == course }
        print("app \(version): \(course) x\(c.count), \(c.first?.chapters.count ?? 0) chapters, \(c.first?.cards.count ?? 0) cards")
    }
    print("app \(version): \(seen.count) decks shown, repeated stableIds: \(repeated)")
}
