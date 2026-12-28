// Country-aware role classifier separating confirmed supervisors (`staff`)
// from unverified/contract research staff (`researcher`) and other roles.
// Classes: staff | researcher | postdoc | student | tech | emeritus | guest | unknown
const t = (re, s) => re.test(s);
const DACH = new Set(['DEU', 'AUT', 'CHE']);
const JPN_SET = new Set(['JPN']);
const NA_USCA = new Set(['USA', 'CAN']);

/**
 * Classify a researcher's role string using optional ISO3 country conventions.
 * @param {string} role
 * @param {string} [iso='']
 * @returns {'staff'|'researcher'|'postdoc'|'student'|'tech'|'emeritus'|'guest'|'unknown'}
 */
function roleClass(role, iso = '') {
  const s = (role || '').toLowerCase().trim();
  const code = (iso || '').toUpperCase().trim();
  if (!s) return 'unknown';
  if (/^chưa rõ|trang không ghi vai trò/.test(s)) return 'unknown';

  // Explicitly mixed/unseparated rosters stay `unknown`.
  if (
    t(/postdoc\s*\/\s*ncs|pd\s*\/\s*ncs|ncs\s*\/\s*nhân sự|biên chế, pd, ncs|postdoc\/ncs|nghiên cứu viên\s*\/\s*nghiên cứu sinh|nhà khoa học\s*\/\s*nghiên cứu sinh|không phân loại|chưa tách|ncs\s*\/\s*nghiên cứu viên|nghiên cứu viên trẻ\s*\/\s*ncs|nghiên cứu sinh\s*\/\s*trợ lý nghiên cứu|trợ giảng \/ trợ lý nghiên cứu \(assistant/, s) &&
    !t(/^nghiên cứu sinh;/, s)
  ) return 'unknown';

  if (t(/emerit|émérite|danh dự|nghỉ hưu|đã mất|cựu |nguyên giám đốc/, s)) return 'emeritus';

  if (
    t(/nghiên cứu sinh|doctorant|doktorand|(^|[^a-zà-ỹ])ncs([^a-zà-ỹ]|$)|phd student|học viên|thạc sĩ|cử nhân|sinh viên|thực tập|doctorandus|aspirant(e)? fnrs|boursi.re de doctorat|\bjrf\b|\bsrf\b|stipendiat/, s) &&
    (!t(/^(giáo sư|gs|giảng viên|trưởng|nghiên cứu viên|phó|nhà khoa học|nhà nghiên cứu|nhà thiên văn)|hướng dẫn nghiên cứu sinh/, s) || t(/^nghiên cứu viên trẻ/, s))
  ) return 'student';

  if (
    t(/khách|thỉnh giảng|visiting|bên ngoài|ngoài trường|ngoài viện|auswärtig|liên kết|cộng tác|associato|biệt phái|adjunct|kiêm nhiệm|học giả/, s) &&
    !t(/phó giáo sư|professore associato|professoressa associata|associate professor|professor associat|giáo sư ngoài biên chế \(adjunct professor/, s)
  ) return 'guest';

  if (t(/^trợ lý nghiên cứu(?! cao cấp)|research assistant/, s) && !t(/giáo sư|nghiên cứu viên|nhà nghiên cứu|tiến sĩ|giảng viên/, s)) return 'tech';
  if (t(/^trợ lý hành chính|hành chính/, s) && !t(/giáo sư|nghiên cứu viên|nhà nghiên cứu/, s)) return 'tech';
  // UNAM / Latin America técnico académico is technical staff, not PhD supervisor.
  if (t(/kỹ thuật viên học thuật|técnico académico/, s)) return 'tech';

  if (t(/bằng cao nhất m\.sc/, s) && !t(/giáo sư|trưởng nhóm|quản lý|điều phối/, s)) return 'postdoc';

  if (
    t(/sau tiến sĩ|postdoc|post-doc|^pd( |$|;|\/)(?!\(privat)|^pd \/|\(pd\)|fellow|assegnist|borsist|grant holder|ater|junior scientist|chargé de recherches fnrs|hợp đồng có thời hạn|nghiên cứu viên hợp đồng|nghiên cứu viên trẻ|humboldt|rtd-?a\b|juan de la cierva|margarita salas/, s) &&
    !t(/trưởng nhóm|max planck fellow|academy research fellow|principal research fellow|senior research fellow|finca fellow|giáo sư|^gs|giảng viên|người hướng dẫn.*luận án|vedoucí.*luận án|directeur de thèse|orientador|phản biện luận án/, s)
  ) return 'postdoc';

  if (
    t(/kỹ sư|kỹ thuật|ingénieur|engineer|tecnologo|công nghệ thông tin|cntt|xưởng|quản lý|điều phối|truyền thông|hỗ trợ|logisticien|chuyên viên|chuyên gia|nhân viên|máy tính|dữ liệu|vận hành|thiết bị quang|dự án số|kiến trúc hệ thống|spécialiste|chef de projet|aspirant(e)? \(space\)|dự án|lập trình|thư viện/, s) &&
    !t(/giáo sư|trưởng nhóm|nghiên cứu viên|nhà khoa học|nhà nghiên cứu|^gs|^ncv/, s)
  ) return 'tech';

  // Definite academic / PI / permanent supervisor ranks -> `staff`.
  const hasProfOrPI = t(
    /giáo sư|^gs\b|^pgs\b|gstn|^jp |^gd |^tn |privatdozent|^pd \(privat|^pdz|^pd\b.*trưởng|habil\.|trưởng (nhóm|khoa|bộ môn|bộ phận|phòng|lab|ban|đài|trung tâm|dự án|bộ)|^trưởng$|giám đốc|viện trưởng|chủ nhiệm|phụ trách|ban (giám đốc|điều hành)|lehrstuhl|docent|dosentti|førsteamanuensis|universitetslektor|\buhd\b|\bud\b|\breader\b|catedr|titular|professeur|professor|professore|directeur de recherche|directrice de recherche|dirigente|primo ricercatore|astronom[eo]?(?!.*trợ lý)|physicien.*cnap|staff scientist|senior (research )?scientist|principal (research )?(scientist|fellow|investigator)|lead scientist|chief scientist|nghiên cứu viên cao cấp|nghiên cứu viên chính|nhà nghiên cứu cao cấp|nhà khoa học cao cấp|academy research fellow|max planck fellow|finca fellow|eso.*faculty|science faculty|người hướng dẫn.*luận án|vedoucí.*luận án|directeur de thèse|orientador|chủ nhiệm dự án|\bpi\b|tenure|rtd-?b\b|\brtt\b|博导|硕导|研究员|교수|教授|准教授/,
    s
  );

  // Teaching-only / non-PI explicit roles -> `researcher`.
  const isTeachingOnly =
    t(/teaching (professor|faculty|fellow|assistant)|giảng viên giảng dạy|trợ lý giảng dạy|\binstructor\b|\bedip\b|lehrbeauftragte|profesor de asignatura/, s) &&
    !t(/giáo sư(?! giảng dạy)|professor(?!.*teaching)|trưởng nhóm|người hướng dẫn.*luận án|vedoucí.*luận án|directeur de thèse|orientador/, s);
  if (isTeachingOnly) return 'researcher';

  // POL-on dissertation reviewers (not confirmed specialists/supervisors in the field) -> `researcher`.
  if (t(/phản biện luận án/, s) && !t(/hướng dẫn luận án/, s)) return 'researcher';

  // DACH Wissenschaftliche/r Mitarbeiter/in without Habil/PD/Prof/Group Leader -> `researcher`.
  if (DACH.has(code) && t(/wissenschaftliche/, s) && !hasProfOrPI) return 'researcher';

  // Japan Jokyo (助教) works under a Koza professor rather than supervising independently.
  if (JPN_SET.has(code) && t(/助教|jokyo|assistant professor/, s) && !t(/associate professor|准教授|教授/, s)) return 'researcher';

  // Mixed scientist+technician/engineer labels or bare degree without rank -> `researcher`.
  if (t(/nhà nghiên cứu \/ kỹ thuật viên|nhân sự biên chế \(nhà nghiên cứu \/ kỹ sư\)|^tiến sĩ(\s*\(.*\))?$/, s) && !hasProfOrPI) return 'researcher';

  if (hasProfOrPI) return 'staff';

  // Lecturers & mid-level academic ranks depend on national supervision rules.
  const isLecturer = t(/giảng viên|lecturer|maître de conférences|\bmcf\b|chargé de recherche|\bcr\b|ricercatore|ajudant|cán bộ giảng dạy|nhân sự học thuật|akademisch/, s);
  if (isLecturer) {
    if (NA_USCA.has(code) && /^giảng viên(\s*\(lecturer\))?$|^lecturer$/i.test(s)) return 'researcher';
    if (code === 'FRA' && t(/maître de conférences|\bmcf\b|chargé de recherche|\bcr\b/, s) && !t(/\bhdr\b|directeur de thèse|hướng dẫn luận án/, s)) return 'researcher';
    return 'staff';
  }

  // Explicit permanent Vietnamese markers without mixed tech/engineer tags -> `staff`.
  if (t(/biên chế|cán bộ nghiên cứu chính thức|nhà nghiên cứu chính thức|trợ lý nghiên cứu cao cấp|research council|nhà thiên văn|nhà vật lý|cố vấn/, s) && !t(/kỹ thuật viên|kỹ sư/, s)) {
    return 'staff';
  }

  // Remaining generic researcher/scientist labels without verified supervision authority -> `researcher`.
  if (t(/nghiên cứu viên|^ncv\b|nhà nghiên cứu|nhà khoa học|researcher|scientist|research associate|nhân sự nghiên cứu|nhân sự khoa học|cán bộ|quan sát viên|phó\b/, s)) {
    return 'researcher';
  }

  return 'unknown';
}

module.exports = { roleClass };
