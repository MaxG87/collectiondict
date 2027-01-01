# Changelog

## [1.1.1](https://github.com/MaxG87/collectiondict/compare/v1.1.0...v1.1.1) (2027-01-01)


### Dependencies

* Bump all transitive dependencies ([76e5b16](https://github.com/MaxG87/collectiondict/commit/76e5b16094a9250826e8c9355d34fa687a8fef19))

## [1.1.0](https://github.com/MaxG87/collectiondict/compare/v1.0.0...v1.1.0) (2027-01-01)


### Features

* accept parameterised collection types such as list[int] ([d98e8db](https://github.com/MaxG87/collectiondict/commit/d98e8dbb02f6b153a78c42cdd3e2ba76167096cb))
* accept parameterised collection types such as list[int] ([ef36011](https://github.com/MaxG87/collectiondict/commit/ef360115bb40084b3febf7c72e7722ba81dbd6f1))


### Bug Fixes

* **ci:** Update release-please workflow ([0cc98a3](https://github.com/MaxG87/collectiondict/commit/0cc98a3ba4f341c7c6662f7518c139a44b2c2c33))
* **docs:** Fix minor typo ([fd42f92](https://github.com/MaxG87/collectiondict/commit/fd42f921bcb7c70fd97523cae9c6f580b1209463))


### Performance Improvements

* avoid quadratic frozenset aggregation ([d77dd2c](https://github.com/MaxG87/collectiondict/commit/d77dd2c3b00872e6045ed4eb73a4ce8b7d92f3a1))
* avoid quadratic tuple aggregation ([0640462](https://github.com/MaxG87/collectiondict/commit/0640462077f7af28489e93b58658bf3de62e7a07))


### Dependencies

* Bump minimum Python version to 3.11 ([dd4b532](https://github.com/MaxG87/collectiondict/commit/dd4b532e1d82cf238abd39c507b94b3c3782e7fb))
* **dev:** Bump all development dependencies ([9ca5cb2](https://github.com/MaxG87/collectiondict/commit/9ca5cb213126b34604803bc18cb0090d694c02a6))
* **dev:** Drop pynvim ([afbf0ff](https://github.com/MaxG87/collectiondict/commit/afbf0ff133b80cbe4b9069dc7a070320ed6c3eb1))


### Documentation

* qualify multimapping roundtrip ([831a5d2](https://github.com/MaxG87/collectiondict/commit/831a5d23bded1b706bb6b4f6373e33bc9ad1a86f))

## [1.0.0](https://github.com/MaxG87/collectiondict/compare/v0.5.0...v1.0.0) (2025-02-16)


### Build System

* switched to `uv` for project management
* some internal improvements regarding CI/CD automation

## [0.5.0](https://github.com/MaxG87/collectiondict/compare/v0.4.0...v0.5.0) (2024-11-27)


### Documentation

* Remove two fill words ([d6477ed](https://github.com/MaxG87/collectiondict/commit/d6477ed4ace223e3b42f069e7f32cf3c793bd8ee))


### Miscellaneous Chores

* release 0.5.0 ([c49b460](https://github.com/MaxG87/collectiondict/commit/c49b46035b32822c74dccaba66f028d791eed4d3))

## [0.4.0](https://github.com/MaxG87/collectiondict/compare/v0.3.0...v0.4.0) (2024-04-16)


### Features

* Add reverse_multimapping ([d52b2aa](https://github.com/MaxG87/collectiondict/commit/d52b2aa096754104171be0bc96eefadad8f042fc))


### Documentation

* Add docstring for `reverse_multimapping` ([8e3fea7](https://github.com/MaxG87/collectiondict/commit/8e3fea775bb3478cc43f5c4236982d742c33d667))
* Add general explanations to README ([acc0bf5](https://github.com/MaxG87/collectiondict/commit/acc0bf5ac0e54aa9c05799738afb7b668dba9ee6))
* Improve docstring of `reverse_mapping` ([1101fd1](https://github.com/MaxG87/collectiondict/commit/1101fd13ee3e5ed452604eb584b234223c03c050))
* Move parts of collectiondict's docstring to README ([00c4c54](https://github.com/MaxG87/collectiondict/commit/00c4c54461ae717c51080b85f4090d8b872602db))
* Move parts of reverse_mapping's docstring to README ([d1abd89](https://github.com/MaxG87/collectiondict/commit/d1abd8965545386b36a60a32b17cde5333d6fe0d))
* Move parts of reverse_multimapping's docstring to README ([20ec412](https://github.com/MaxG87/collectiondict/commit/20ec41287739ec0b87f93d9b28c781bde9f375c4))

## [0.3.0](https://github.com/MaxG87/collectiondict/compare/v0.2.0...v0.3.0) (2024-04-12)


### Features

* Add reverse_mapping to map from values to keys ([b70c94d](https://github.com/MaxG87/collectiondict/commit/b70c94de0947e85cb49b41ce76f23b48dffb7099))


### Documentation

* Improve docstring to handle two aspects ([2e9d8bf](https://github.com/MaxG87/collectiondict/commit/2e9d8bf5e00e6e2d938e60cb465ae373f8b729ca))
* Improve presentation on PyPI ([ac0f4a5](https://github.com/MaxG87/collectiondict/commit/ac0f4a55a8ddccca2abd5d4efefb69f48b32cfb3))
* Provide link to Changelog on PyPI ([c0c0f1c](https://github.com/MaxG87/collectiondict/commit/c0c0f1c8369ce8c7041d798c06de258551c1f60c))

## [0.2.0](https://github.com/MaxG87/collectiondict/compare/v0.1.0...v0.2.0) (2024-03-22)


### Features

* Add support for Counter ([bdf1797](https://github.com/MaxG87/collectiondict/commit/bdf1797e8ef92b8066db5de4e0573f3233e86999))
* Extend support to tuples ([8d0f98a](https://github.com/MaxG87/collectiondict/commit/8d0f98aa5ff0ff1bbb821f4a54379fe0154a98d9))
* Support subtypes of all built-in collections ([1487a21](https://github.com/MaxG87/collectiondict/commit/1487a21a3671074d7f773eef703c3b783fec742a))


### Documentation

* Create docstring for main function ([a9e669c](https://github.com/MaxG87/collectiondict/commit/a9e669c6743b0505516ce7f934a52e9b1f0e1716))
* Improve error message on invalid collection types ([c091886](https://github.com/MaxG87/collectiondict/commit/c091886332923fb08f518abd70b39273ef326732))

## 0.1.0 (2024-03-20)


### Features

* Add implementation for frozensets ([04ac0af](https://github.com/MaxG87/collectiondict/commit/04ac0afa64504e0767e56aa67363aea10a614444))
* Add implementation for lists ([defce0e](https://github.com/MaxG87/collectiondict/commit/defce0e3ecad4f6ef6e7ecd14fc2200d694e70db))
* Add implementation for sets ([ccd52e6](https://github.com/MaxG87/collectiondict/commit/ccd52e637c0f0c5d3d820cac30fb2886a31ada47))
