# Adoption Checklist

Этот чеклист используется после создания нового проекта из шаблона через GitHub, GitLab, Gitea, Forgejo, Codeberg, Bitbucket, Azure DevOps или другую Git-based платформу.

Цель: быстро перевести репозиторий из `template` mode в `project` mode и записать минимальные факты, без которых агентам придется гадать.

## 1. Зафиксировать источник требований

- [ ] Если есть готовое ТЗ, положить его в корень как `SPEC.md`.
- [ ] Если `SPEC.md` отсутствует, провести интерактивное уточнение с оператором.
- [ ] Перенести устойчивые требования из `SPEC.md` или чата в документы под `docs/`.
- [ ] Не оставлять важные решения только в chat history.

## 2. Переключить режим репозитория

- [ ] В `AGENTS.md` заменить current repository mode с `template` на `project`.
- [ ] В `docs/project-spec.md` заменить current mode с `template` на `project`.
- [ ] Проверить, что оставшиеся плейсхолдеры не блокируют ближайшую реализацию.

## 3. Заполнить проектную идентичность

Обновить `docs/project-spec.md`:

- [ ] название проекта;
- [ ] тип продукта или системы;
- [ ] основная цель;
- [ ] пользователи или операторы;
- [ ] целевые платформы или среды;
- [ ] основной стек;
- [ ] baseline runtime, SDK, toolchain или hardware;
- [ ] текущая стадия зрелости.

## 4. Уточнить цели и нецели

Обновить `docs/project-spec.md`:

- [ ] 2-5 конкретных целей проекта;
- [ ] 2-5 явных non-goals;
- [ ] key functional expectations;
- [ ] high-risk areas;
- [ ] технические ограничения, которые нельзя угадать безопасно.

## 5. Уточнить язык и UX

Обновить `docs/accessibility-and-ux-requirements.md`:

- [ ] кто является primary user/operator;
- [ ] язык operator-facing коммуникации;
- [ ] язык UI, CLI, API, логов или сообщений в коде;
- [ ] accessibility requirements;
- [ ] ограничения среды и skill level assumptions;
- [ ] forbidden UX outcomes для конкретного проекта.

## 6. Зафиксировать продуктовые и distribution-правила

Обновить `docs/product-and-distribution-requirements.md`:

- [ ] supported platforms/environments;
- [ ] distribution model;
- [ ] licensing model;
- [ ] data sensitivity level;
- [ ] security/privacy assumptions;
- [ ] update, rollback, migration и recovery expectations.

## 7. Зафиксировать архитектурные решения

Обновить `docs/architecture-decisions.md`:

- [ ] добавить ADR для выбранного стека;
- [ ] добавить ADR для архитектурного стиля;
- [ ] записать rejected directions, если их важно не повторять;
- [ ] описать component boundaries, если они уже известны;
- [ ] записать open architecture questions вместо скрытых догадок.

## 8. Проверить native и внешние зависимости

Обновить `docs/native-dependencies.md`:

- [ ] подтвердить, что native dependencies отсутствуют; или
- [ ] перечислить binary/native/hardware/toolchain зависимости с источником, версией, лицензией и способом проверки.

## 9. Создать первые feature cards

- [ ] Для крупной фичи использовать `docs/features/TEMPLATE.md`.
- [ ] Для маленькой, но не тривиальной задачи использовать `docs/features/MINI-TEMPLATE.md`.
- [ ] Назвать файл по схеме `F-0001-short-title.md`.
- [ ] Зафиксировать acceptance criteria до реализации.

## 10. Прогнать проверку документов

В template mode:

```powershell
python tools/validate-docs.py
```

В project mode:

```powershell
python tools/validate-docs.py --mode project
```

Проверка должна проходить перед началом существенной реализации или перед передачей проекта следующему агенту.
