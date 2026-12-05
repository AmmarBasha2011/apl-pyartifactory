"""مولّد تلقائياً — مكتبة pyartifactory لـ APL.

مكتبة pyartifactory للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyartifactory، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYARTIFACTORY_FUNCS = {
    "بيارتيفاكتوري_استثناء_ارتيفاكت_نوت_فاوند_خطأ": "pyartifactory.exception.ArtifactNotFoundError",
    "بيارتيفاكتوري_استثناء_ارتيفاكتوري_خطأ": "pyartifactory.exception.ArtifactoryError",
    "بيارتيفاكتوري_استثناء_باد_بروبيرتيس_خطأ": "pyartifactory.exception.BadPropertiesError",
    "بيارتيفاكتوري_استثناء_بروبيرتي_نوت_فاوند_خطأ": "pyartifactory.exception.PropertyNotFoundError",
    "بيارتيفاكتوري_استثناء_بويلد_نوت_فاوند_خطأ": "pyartifactory.exception.BuildNotFoundError",
    "بيارتيفاكتوري_استثناء_بيرميسيون_الريدي_يكسيستس_خطأ": "pyartifactory.exception.PermissionAlreadyExistsError",
    "بيارتيفاكتوري_استثناء_بيرميسيون_نوت_فاوند_خطأ": "pyartifactory.exception.PermissionNotFoundError",
    "بيارتيفاكتوري_استثناء_جمّع_الريدي_يكسيستس_خطأ": "pyartifactory.exception.GroupAlreadyExistsError",
    "بيارتيفاكتوري_استثناء_جمّع_نوت_فاوند_خطأ": "pyartifactory.exception.GroupNotFoundError",
    "بيارتيفاكتوري_استثناء_ريبوسيتوري_الريدي_يكسيستس_خطأ": "pyartifactory.exception.RepositoryAlreadyExistsError",
    "بيارتيفاكتوري_استثناء_ريبوسيتوري_نوت_فاوند_خطأ": "pyartifactory.exception.RepositoryNotFoundError",
    "بيارتيفاكتوري_استثناء_وسير_الريدي_يكسيستس_خطأ": "pyartifactory.exception.UserAlreadyExistsError",
    "بيارتيفاكتوري_استثناء_وسير_نوت_فاوند_خطأ": "pyartifactory.exception.UserNotFoundError",
    "بيارتيفاكتوري_استثناء_ينفاليد_توكين_بيانات_خطأ": "pyartifactory.exception.InvalidTokenDataError",
    "بيارتيفاكتوري_موديلس_ارتيفاكت_ارتيفاكت_إحصاءات_ريسبونس": "pyartifactory.models.artifact.ArtifactStatsResponse",
    "بيارتيفاكتوري_موديلس_ارتيفاكت_ارتيفاكت_بروبيرتيس_ريسبونس": "pyartifactory.models.artifact.ArtifactPropertiesResponse",
    "بيارتيفاكتوري_موديلس_ارتيفاكت_ارتيفاكت_فولدير_معلومات_ريسبونس": "pyartifactory.models.artifact.ArtifactFolderInfoResponse",
    "بيارتيفاكتوري_موديلس_ارتيفاكت_ارتيفاكت_قائمة_ريسبونس": "pyartifactory.models.artifact.ArtifactListResponse",
    "بيارتيفاكتوري_موديلس_ارتيفاكت_ارتيفاكت_قائمة_فولدير_ريسبونس": "pyartifactory.models.artifact.ArtifactListFolderResponse",
    "بيارتيفاكتوري_موديلس_ارتيفاكت_ارتيفاكت_قائمة_ملف_ريسبونس": "pyartifactory.models.artifact.ArtifactListFileResponse",
    "بيارتيفاكتوري_موديلس_ارتيفاكت_ارتيفاكت_قائمة_ينتري_ريسبونس": "pyartifactory.models.artifact.ArtifactListEntryResponse",
    "بيارتيفاكتوري_موديلس_ارتيفاكت_ارتيفاكت_معلومات_ريسبونس_أساس": "pyartifactory.models.artifact.ArtifactInfoResponseBase",
    "بيارتيفاكتوري_موديلس_ارتيفاكت_ارتيفاكت_ملف_معلومات_ريسبونس": "pyartifactory.models.artifact.ArtifactFileInfoResponse",
    "بيارتيفاكتوري_موديلس_ارتيفاكت_تشيكسومس": "pyartifactory.models.artifact.Checksums",
    "بيارتيفاكتوري_موديلس_ارتيفاكت_تشيكسومس_جلب_هاشير": "pyartifactory.models.artifact.Checksums.get_hasher",
    "بيارتيفاكتوري_موديلس_ارتيفاكت_تشيكسومس_جينيرات": "pyartifactory.models.artifact.Checksums.generate",
    "بيارتيفاكتوري_موديلس_ارتيفاكت_تشيلد": "pyartifactory.models.artifact.Child",
    "بيارتيفاكتوري_موديلس_ارتيفاكت_وريجينال_تشيكسومس": "pyartifactory.models.artifact.OriginalChecksums",
    "بيارتيفاكتوري_موديلس_اوث_ابي_مفتاح_موديل": "pyartifactory.models.auth.ApiKeyModel",
    "بيارتيفاكتوري_موديلس_اوث_اكسيس_توكين_موديل": "pyartifactory.models.auth.AccessTokenModel",
    "بيارتيفاكتوري_موديلس_اوث_اوث_موديل": "pyartifactory.models.auth.AuthModel",
    "بيارتيفاكتوري_موديلس_اوث_باسورد_موديل": "pyartifactory.models.auth.PasswordModel",
    "بيارتيفاكتوري_موديلس_بويلد_ارتيفاكتس": "pyartifactory.models.build.Artifacts",
    "بيارتيفاكتوري_موديلس_بويلد_افيكتيد_يسوي": "pyartifactory.models.build.AffectedIssue",
    "بيارتيفاكتوري_موديلس_بويلد_بويلد_إنشاء_ريكويست": "pyartifactory.models.build.BuildCreateRequest",
    "بيارتيفاكتوري_موديلس_بويلد_بويلد_اجينت": "pyartifactory.models.build.BuildAgent",
    "بيارتيفاكتوري_موديلس_بويلد_بويلد_احذف_ريكويست": "pyartifactory.models.build.BuildDeleteRequest",
    "بيارتيفاكتوري_موديلس_بويلد_بويلد_احذف_ريكويست_تشيك_أرقام_ور_احذف_كل": "pyartifactory.models.build.BuildDeleteRequest.check_numbers_or_delete_all",
    "بيارتيفاكتوري_موديلس_بويلد_بويلد_احذف_ريكويست_سيرياليز_موديل": "pyartifactory.models.build.BuildDeleteRequest.serialize_model",
    "بيارتيفاكتوري_موديلس_بويلد_بويلد_ارتيفاكت": "pyartifactory.models.build.BuildArtifact",
    "بيارتيفاكتوري_موديلس_بويلد_بويلد_بروبيرتيس": "pyartifactory.models.build.BuildProperties",
    "بيارتيفاكتوري_موديلس_بويلد_بويلد_بروبيرتيس_إلى_كويري_نص": "pyartifactory.models.build.BuildProperties.to_query_string",
    "بيارتيفاكتوري_موديلس_بويلد_بويلد_بروموتيون_ريكويست": "pyartifactory.models.build.BuildPromotionRequest",
    "بيارتيفاكتوري_موديلس_بويلد_بويلد_بروموتيون_نتيجة": "pyartifactory.models.build.BuildPromotionResult",
    "بيارتيفاكتوري_موديلس_بويلد_بويلد_خطأ": "pyartifactory.models.build.BuildError",
    "بيارتيفاكتوري_موديلس_بويلد_بويلد_خطأ_إلى_خطأ_ميساج": "pyartifactory.models.build.BuildError.to_error_message",
    "بيارتيفاكتوري_موديلس_بويلد_بويلد_خطأ_ديتيل": "pyartifactory.models.build.BuildErrorDetail",
    "بيارتيفاكتوري_موديلس_بويلد_بويلد_ديف_ريسبونس": "pyartifactory.models.build.BuildDiffResponse",
    "بيارتيفاكتوري_موديلس_بويلد_بويلد_ديف_ريسبونس_ديتيل": "pyartifactory.models.build.BuildDiffResponseDetail",
    "بيارتيفاكتوري_موديلس_بويلد_بويلد_رونس": "pyartifactory.models.build.BuildRuns",
    "بيارتيفاكتوري_موديلس_بويلد_بويلد_ريتينتيون": "pyartifactory.models.build.BuildRetention",
    "بيارتيفاكتوري_موديلس_بويلد_بويلد_سينجل_مودول": "pyartifactory.models.build.BuildSingleModule",
    "بيارتيفاكتوري_موديلس_بويلد_بويلد_قائمة_ريسبونس": "pyartifactory.models.build.BuildListResponse",
    "بيارتيفاكتوري_موديلس_بويلد_بويلد_معلومات": "pyartifactory.models.build.BuildInfo",
    "بيارتيفاكتوري_موديلس_بويلد_بويلد_معلومات_ديتيل": "pyartifactory.models.build.BuildInfoDetail",
    "بيارتيفاكتوري_موديلس_بويلد_بويلد_مودوليس": "pyartifactory.models.build.BuildModules",
    "بيارتيفاكتوري_موديلس_بويلد_تراكير": "pyartifactory.models.build.Tracker",
    "بيارتيفاكتوري_موديلس_بويلد_ديبيندينسيس": "pyartifactory.models.build.Dependencies",
    "بيارتيفاكتوري_موديلس_بويلد_سيمبل_بويلد": "pyartifactory.models.build.SimpleBuild",
    "بيارتيفاكتوري_موديلس_بويلد_شغّل": "pyartifactory.models.build.Run",
    "بيارتيفاكتوري_موديلس_بويلد_فكس": "pyartifactory.models.build.Vcs",
    "بيارتيفاكتوري_موديلس_بويلد_ليسينس_كونترول": "pyartifactory.models.build.LicenseControl",
    "بيارتيفاكتوري_موديلس_بويلد_يسوي": "pyartifactory.models.build.Issue",
    "بيارتيفاكتوري_موديلس_بيرميسيون_أساس_بيرميسيون_V_2": "pyartifactory.models.permission.BasePermissionV2",
    "بيارتيفاكتوري_موديلس_بيرميسيون_برينسيبالس_بيرميسيون": "pyartifactory.models.permission.PrincipalsPermission",
    "بيارتيفاكتوري_موديلس_بيرميسيون_برينسيبالس_بيرميسيون_V_2": "pyartifactory.models.permission.PrincipalsPermissionV2",
    "بيارتيفاكتوري_موديلس_بيرميسيون_بويلد_V_2": "pyartifactory.models.permission.BuildV2",
    "بيارتيفاكتوري_موديلس_بيرميسيون_بيرميسيون": "pyartifactory.models.permission.Permission",
    "بيارتيفاكتوري_موديلس_بيرميسيون_بيرميسيون_V_2": "pyartifactory.models.permission.PermissionV2",
    "بيارتيفاكتوري_موديلس_بيرميسيون_بيرميسيون_ينوم": "pyartifactory.models.permission.PermissionEnum",
    "بيارتيفاكتوري_موديلس_بيرميسيون_بيرميسيون_ينوم_V_2": "pyartifactory.models.permission.PermissionEnumV2",
    "بيارتيفاكتوري_موديلس_بيرميسيون_ريبو_V_2": "pyartifactory.models.permission.RepoV2",
    "بيارتيفاكتوري_موديلس_بيرميسيون_ريليس_بوندل_V_2": "pyartifactory.models.permission.ReleaseBundleV2",
    "بيارتيفاكتوري_موديلس_بيرميسيون_سيمبل_بيرميسيون": "pyartifactory.models.permission.SimplePermission",
    "بيارتيفاكتوري_موديلس_جمّع_جمّع": "pyartifactory.models.group.Group",
    "بيارتيفاكتوري_موديلس_جمّع_سيمبل_جمّع": "pyartifactory.models.group.SimpleGroup",
    "بيارتيفاكتوري_موديلس_ريبوسيتوري_R_كلاس_ينوم": "pyartifactory.models.repository.RClassEnum",
    "بيارتيفاكتوري_موديلس_ريبوسيتوري_أساس_ريبوسيتوري_موديل": "pyartifactory.models.repository.BaseRepositoryModel",
    "بيارتيفاكتوري_موديلس_ريبوسيتوري_إحصاءات": "pyartifactory.models.repository.Statistics",
    "بيارتيفاكتوري_موديلس_ريبوسيتوري_باكاج_نوع_ينوم": "pyartifactory.models.repository.PackageTypeEnum",
    "بيارتيفاكتوري_موديلس_ريبوسيتوري_بروبيرتيس": "pyartifactory.models.repository.Properties",
    "بيارتيفاكتوري_موديلس_ريبوسيتوري_بوم_ريبو_ريف_كلينوب_بوليسي": "pyartifactory.models.repository.PomRepoRefCleanupPolicy",
    "بيارتيفاكتوري_موديلس_ريبوسيتوري_تشيكسوم_بوليسي_نوع": "pyartifactory.models.repository.ChecksumPolicyType",
    "بيارتيفاكتوري_موديلس_ريبوسيتوري_ريموت_ريبوسيتوري": "pyartifactory.models.repository.RemoteRepository",
    "بيارتيفاكتوري_موديلس_ريبوسيتوري_ريموت_ريبوسيتوري_ريسبونس": "pyartifactory.models.repository.RemoteRepositoryResponse",
    "بيارتيفاكتوري_موديلس_ريبوسيتوري_ساورك": "pyartifactory.models.repository.Source",
    "بيارتيفاكتوري_موديلس_ريبوسيتوري_سنابشوت_فيرسيون_بيهافيور": "pyartifactory.models.repository.SnapshotVersionBehavior",
    "بيارتيفاكتوري_موديلس_ريبوسيتوري_سيمبل_ريبوسيتوري": "pyartifactory.models.repository.SimpleRepository",
    "بيارتيفاكتوري_موديلس_ريبوسيتوري_فكس_جيت_بروفيدير_ينوم": "pyartifactory.models.repository.VcsGitProviderEnum",
    "بيارتيفاكتوري_موديلس_ريبوسيتوري_فيديراتيد_أساس_ريبوستوري_موديل": "pyartifactory.models.repository.FederatedBaseRepostoryModel",
    "بيارتيفاكتوري_موديلس_ريبوسيتوري_فيديراتيد_ريبوسيتوري": "pyartifactory.models.repository.FederatedRepository",
    "بيارتيفاكتوري_موديلس_ريبوسيتوري_فيديراتيد_ريبوسيتوري_ريسبونس": "pyartifactory.models.repository.FederatedRepositoryResponse",
    "بيارتيفاكتوري_موديلس_ريبوسيتوري_فيديراتيد_ميمبيرس": "pyartifactory.models.repository.FederatedMembers",
    "بيارتيفاكتوري_موديلس_ريبوسيتوري_فيديراتيد_ميمبيرس_ريسبونس": "pyartifactory.models.repository.FederatedMembersResponse",
    "بيارتيفاكتوري_موديلس_ريبوسيتوري_فيرتوال_ريبوسيتوري": "pyartifactory.models.repository.VirtualRepository",
    "بيارتيفاكتوري_موديلس_ريبوسيتوري_فيرتوال_ريبوسيتوري_ريسبونس": "pyartifactory.models.repository.VirtualRepositoryResponse",
    "بيارتيفاكتوري_موديلس_ريبوسيتوري_كونتينت_سينتشرونيساتيون": "pyartifactory.models.repository.ContentSynchronisation",
    "بيارتيفاكتوري_موديلس_ريبوسيتوري_لوكال_ريبوسيتوري": "pyartifactory.models.repository.LocalRepository",
    "بيارتيفاكتوري_موديلس_ريبوسيتوري_لوكال_ريبوسيتوري_ريسبونس": "pyartifactory.models.repository.LocalRepositoryResponse",
    "بيارتيفاكتوري_موديلس_وسير_أساس_وسير_موديل": "pyartifactory.models.user.BaseUserModel",
    "بيارتيفاكتوري_موديلس_وسير_جديد_وسير": "pyartifactory.models.user.NewUser",
    "بيارتيفاكتوري_موديلس_وسير_سيمبل_وسير": "pyartifactory.models.user.SimpleUser",
    "بيارتيفاكتوري_موديلس_وسير_وسير": "pyartifactory.models.user.User",
    "بيارتيفاكتوري_موديلس_وسير_وسير_ريسبونس": "pyartifactory.models.user.UserResponse",
    "بيارتيفاكتوري_وبجيكتس_ارتيفاكت_ارتيفاكتوري_ارتيفاكت": "pyartifactory.objects.artifact.ArtifactoryArtifact",
    "بيارتيفاكتوري_وبجيكتس_ارتيفاكت_ارتيفاكتوري_ارتيفاكت_إحصاءات": "pyartifactory.objects.artifact.ArtifactoryArtifact.stats",
    "بيارتيفاكتوري_وبجيكتس_ارتيفاكت_ارتيفاكتوري_ارتيفاكت_احذف": "pyartifactory.objects.artifact.ArtifactoryArtifact.delete",
    "بيارتيفاكتوري_وبجيكتس_ارتيفاكت_ارتيفاكتوري_ارتيفاكت_انسخ": "pyartifactory.objects.artifact.ArtifactoryArtifact.copy",
    "بيارتيفاكتوري_وبجيكتس_ارتيفاكت_ارتيفاكتوري_ارتيفاكت_بروبيرتيس": "pyartifactory.objects.artifact.ArtifactoryArtifact.properties",
    "بيارتيفاكتوري_وبجيكتس_ارتيفاكت_ارتيفاكتوري_ارتيفاكت_تدفق": "pyartifactory.objects.artifact.ArtifactoryArtifact.stream",
    "بيارتيفاكتوري_وبجيكتس_ارتيفاكت_ارتيفاكتوري_ارتيفاكت_حدّث_بروبيرتيس": "pyartifactory.objects.artifact.ArtifactoryArtifact.update_properties",
    "بيارتيفاكتوري_وبجيكتس_ارتيفاكت_ارتيفاكتوري_ارتيفاكت_دونلود": "pyartifactory.objects.artifact.ArtifactoryArtifact.download",
    "بيارتيفاكتوري_وبجيكتس_ارتيفاكت_ارتيفاكتوري_ارتيفاكت_ديبلوي": "pyartifactory.objects.artifact.ArtifactoryArtifact.deploy",
    "بيارتيفاكتوري_وبجيكتس_ارتيفاكت_ارتيفاكتوري_ارتيفاكت_ضبط_بروبيرتيس": "pyartifactory.objects.artifact.ArtifactoryArtifact.set_properties",
    "بيارتيفاكتوري_وبجيكتس_ارتيفاكت_ارتيفاكتوري_ارتيفاكت_قائمة": "pyartifactory.objects.artifact.ArtifactoryArtifact.list",
    "بيارتيفاكتوري_وبجيكتس_ارتيفاكت_ارتيفاكتوري_ارتيفاكت_معلومات": "pyartifactory.objects.artifact.ArtifactoryArtifact.info",
    "بيارتيفاكتوري_وبجيكتس_ارتيفاكت_ارتيفاكتوري_ارتيفاكت_موف": "pyartifactory.objects.artifact.ArtifactoryArtifact.move",
    "بيارتيفاكتوري_وبجيكتس_ارتيفاكتوري_ارتيفاكتوري": "pyartifactory.objects.artifactory.Artifactory",
    "بيارتيفاكتوري_وبجيكتس_بويلد_ارتيفاكتوري_بويلد": "pyartifactory.objects.build.ArtifactoryBuild",
    "بيارتيفاكتوري_وبجيكتس_بويلد_ارتيفاكتوري_بويلد_إنشاء_بويلد": "pyartifactory.objects.build.ArtifactoryBuild.create_build",
    "بيارتيفاكتوري_وبجيكتس_بويلد_ارتيفاكتوري_بويلد_احذف": "pyartifactory.objects.build.ArtifactoryBuild.delete",
    "بيارتيفاكتوري_وبجيكتس_بويلد_ارتيفاكتوري_بويلد_بروموت_بويلد": "pyartifactory.objects.build.ArtifactoryBuild.promote_build",
    "بيارتيفاكتوري_وبجيكتس_بويلد_ارتيفاكتوري_بويلد_بويلد_ديف": "pyartifactory.objects.build.ArtifactoryBuild.build_diff",
    "بيارتيفاكتوري_وبجيكتس_بويلد_ارتيفاكتوري_بويلد_بويلد_رينام": "pyartifactory.objects.build.ArtifactoryBuild.build_rename",
    "بيارتيفاكتوري_وبجيكتس_بويلد_ارتيفاكتوري_بويلد_جلب_بويلد_رونس": "pyartifactory.objects.build.ArtifactoryBuild.get_build_runs",
    "بيارتيفاكتوري_وبجيكتس_بويلد_ارتيفاكتوري_بويلد_جلب_بويلد_معلومات": "pyartifactory.objects.build.ArtifactoryBuild.get_build_info",
    "بيارتيفاكتوري_وبجيكتس_بويلد_ارتيفاكتوري_بويلد_قائمة": "pyartifactory.objects.build.ArtifactoryBuild.list",
    "بيارتيفاكتوري_وبجيكتس_بيرميسيون_ارتيفاكتوري_بيرميسيون": "pyartifactory.objects.permission.ArtifactoryPermission",
    "بيارتيفاكتوري_وبجيكتس_بيرميسيون_ارتيفاكتوري_بيرميسيون_إنشاء": "pyartifactory.objects.permission.ArtifactoryPermission.create",
    "بيارتيفاكتوري_وبجيكتس_بيرميسيون_ارتيفاكتوري_بيرميسيون_احذف": "pyartifactory.objects.permission.ArtifactoryPermission.delete",
    "بيارتيفاكتوري_وبجيكتس_بيرميسيون_ارتيفاكتوري_بيرميسيون_جلب": "pyartifactory.objects.permission.ArtifactoryPermission.get",
    "بيارتيفاكتوري_وبجيكتس_بيرميسيون_ارتيفاكتوري_بيرميسيون_حدّث": "pyartifactory.objects.permission.ArtifactoryPermission.update",
    "بيارتيفاكتوري_وبجيكتس_بيرميسيون_ارتيفاكتوري_بيرميسيون_قائمة": "pyartifactory.objects.permission.ArtifactoryPermission.list",
    "بيارتيفاكتوري_وبجيكتس_جمّع_ارتيفاكتوري_جمّع": "pyartifactory.objects.group.ArtifactoryGroup",
    "بيارتيفاكتوري_وبجيكتس_جمّع_ارتيفاكتوري_جمّع_إنشاء": "pyartifactory.objects.group.ArtifactoryGroup.create",
    "بيارتيفاكتوري_وبجيكتس_جمّع_ارتيفاكتوري_جمّع_احذف": "pyartifactory.objects.group.ArtifactoryGroup.delete",
    "بيارتيفاكتوري_وبجيكتس_جمّع_ارتيفاكتوري_جمّع_جلب": "pyartifactory.objects.group.ArtifactoryGroup.get",
    "بيارتيفاكتوري_وبجيكتس_جمّع_ارتيفاكتوري_جمّع_حدّث": "pyartifactory.objects.group.ArtifactoryGroup.update",
    "بيارتيفاكتوري_وبجيكتس_جمّع_ارتيفاكتوري_جمّع_قائمة": "pyartifactory.objects.group.ArtifactoryGroup.list",
    "بيارتيفاكتوري_وبجيكتس_ريبوسيتوري_ارتيفاكتوري_ريبوسيتوري": "pyartifactory.objects.repository.ArtifactoryRepository",
    "بيارتيفاكتوري_وبجيكتس_ريبوسيتوري_ارتيفاكتوري_ريبوسيتوري_إنشاء_ريبو": "pyartifactory.objects.repository.ArtifactoryRepository.create_repo",
    "بيارتيفاكتوري_وبجيكتس_ريبوسيتوري_ارتيفاكتوري_ريبوسيتوري_احذف": "pyartifactory.objects.repository.ArtifactoryRepository.delete",
    "بيارتيفاكتوري_وبجيكتس_ريبوسيتوري_ارتيفاكتوري_ريبوسيتوري_جلب_ريبو": "pyartifactory.objects.repository.ArtifactoryRepository.get_repo",
    "بيارتيفاكتوري_وبجيكتس_ريبوسيتوري_ارتيفاكتوري_ريبوسيتوري_حدّث_ريبو": "pyartifactory.objects.repository.ArtifactoryRepository.update_repo",
    "بيارتيفاكتوري_وبجيكتس_ريبوسيتوري_ارتيفاكتوري_ريبوسيتوري_قائمة": "pyartifactory.objects.repository.ArtifactoryRepository.list",
    "بيارتيفاكتوري_وبجيكتس_سيكوريتي_ارتيفاكتوري_سيكوريتي": "pyartifactory.objects.security.ArtifactorySecurity",
    "بيارتيفاكتوري_وبجيكتس_سيكوريتي_ارتيفاكتوري_سيكوريتي_إنشاء_ابي_مفتاح": "pyartifactory.objects.security.ArtifactorySecurity.create_api_key",
    "بيارتيفاكتوري_وبجيكتس_سيكوريتي_ارتيفاكتوري_سيكوريتي_إنشاء_اكسيس_توكين": "pyartifactory.objects.security.ArtifactorySecurity.create_access_token",
    "بيارتيفاكتوري_وبجيكتس_سيكوريتي_ارتيفاكتوري_سيكوريتي_جلب_ابي_مفتاح": "pyartifactory.objects.security.ArtifactorySecurity.get_api_key",
    "بيارتيفاكتوري_وبجيكتس_سيكوريتي_ارتيفاكتوري_سيكوريتي_جلب_ينكريبتيد_باسورد": "pyartifactory.objects.security.ArtifactorySecurity.get_encrypted_password",
    "بيارتيفاكتوري_وبجيكتس_سيكوريتي_ارتيفاكتوري_سيكوريتي_ريجينيرات_ابي_مفتاح": "pyartifactory.objects.security.ArtifactorySecurity.regenerate_api_key",
    "بيارتيفاكتوري_وبجيكتس_سيكوريتي_ارتيفاكتوري_سيكوريتي_ريفوك_ابي_مفتاح": "pyartifactory.objects.security.ArtifactorySecurity.revoke_api_key",
    "بيارتيفاكتوري_وبجيكتس_سيكوريتي_ارتيفاكتوري_سيكوريتي_ريفوك_اكسيس_توكين": "pyartifactory.objects.security.ArtifactorySecurity.revoke_access_token",
    "بيارتيفاكتوري_وبجيكتس_سيكوريتي_ارتيفاكتوري_سيكوريتي_ريفوك_وسير_ابي_مفتاح": "pyartifactory.objects.security.ArtifactorySecurity.revoke_user_api_key",
    "بيارتيفاكتوري_وبجيكتس_وبجيكت_ارتيفاكتوري_وبجيكت": "pyartifactory.objects.object.ArtifactoryObject",
    "بيارتيفاكتوري_وبجيكتس_وسير_ارتيفاكتوري_وسير": "pyartifactory.objects.user.ArtifactoryUser",
    "بيارتيفاكتوري_وبجيكتس_وسير_ارتيفاكتوري_وسير_إنشاء": "pyartifactory.objects.user.ArtifactoryUser.create",
    "بيارتيفاكتوري_وبجيكتس_وسير_ارتيفاكتوري_وسير_احذف": "pyartifactory.objects.user.ArtifactoryUser.delete",
    "بيارتيفاكتوري_وبجيكتس_وسير_ارتيفاكتوري_وسير_جلب": "pyartifactory.objects.user.ArtifactoryUser.get",
    "بيارتيفاكتوري_وبجيكتس_وسير_ارتيفاكتوري_وسير_حدّث": "pyartifactory.objects.user.ArtifactoryUser.update",
    "بيارتيفاكتوري_وبجيكتس_وسير_ارتيفاكتوري_وسير_قائمة": "pyartifactory.objects.user.ArtifactoryUser.list",
    "بيارتيفاكتوري_وبجيكتس_وسير_ارتيفاكتوري_وسير_ونلوك": "pyartifactory.objects.user.ArtifactoryUser.unlock",
    "بيارتيفاكتوري_وتيلس_كوستوم_ينكودير": "pyartifactory.utils.custom_encoder",
}

PYARTIFACTORY_CONSTS = {
}

IMPORT_MODULES = ['pyartifactory', 'pyartifactory.exception', 'pyartifactory.models.artifact', 'pyartifactory.models.auth', 'pyartifactory.models.build', 'pyartifactory.models.group', 'pyartifactory.models.permission', 'pyartifactory.models.repository', 'pyartifactory.models.user', 'pyartifactory.objects.artifact', 'pyartifactory.objects.artifactory', 'pyartifactory.objects.build', 'pyartifactory.objects.group', 'pyartifactory.objects.object', 'pyartifactory.objects.permission', 'pyartifactory.objects.repository', 'pyartifactory.objects.security', 'pyartifactory.objects.user', 'pyartifactory.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pyartifactory)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYARTIFACTORY_HELP = [
    "# pyartifactory - مكتبة pyartifactory للغة APL",
]

_PYARTIFACTORY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyartifactory_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYARTIFACTORY_CONSTS:
        return PYARTIFACTORY_CONSTS[word]
    if word in PYARTIFACTORY_FUNCS:
        return PYARTIFACTORY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYARTIFACTORY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYARTIFACTORY_TOKEN.sub(_pyartifactory_replace, text)
