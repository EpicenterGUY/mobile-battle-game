# B265 Bloom & visual polish

블룸 투사체·명중·치유·수호·씨앗 개화·궁극기에 곡선 꽃잎과 겹면, 광원 및 경계를 추가하고 공격과 지원을 구분했다. 이전 핼버드 참격 면, 트라이곤 결정 파쇄, 콜로서스 충격 파편, 풀크럼 격발 다층화를 병행했다. 전투 수치 및 판정 유지. 리퍼 기준의 시각 품질은 실제 화면 검수 전까지 미확정.

- 1100 isolated rendering calls, 384635 finite numeric arguments, save/restore and JS syntax checked.
- Existing function blocks compared: b213ReapArt, b263aTrigonArm, b46Basic, b46Skill, b66qa3Bloom, b66qa3BloomHeal, b78BloomPlant, b75aBloomHeal, b484Cylinder, b66PrismBand, b260Shot, b258IceShot, b259Reach, b264Shot, b255Shot, b257Shot, b252WindShot, b253Shot, b251Shot, b250Shot, b248VesperShot, b222DiscShot, b221KestrelShot, b220CantorShot, b212PrismArt, b239AuroraArt.
- Source comparison is not visual or full gameplay regression; no browser/device testing.
