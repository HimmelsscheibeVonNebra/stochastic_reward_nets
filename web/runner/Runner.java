package modcsweb;

import java.io.FileOutputStream;
import java.io.PrintStream;

/**
 * Mercury 6.2 CLI를 브라우저(CheerpJ)에서 돌리기 위한 얇은 래퍼.
 *
 * System.out/err를 /files/web_output.txt 로 통과시켜(autoflush) JavaScript가
 * cjFileBlob으로 실행 결과를 읽을 수 있게 한다. /files 는 CheerpJ의 쓰기
 * 가능한 영구 가상파일시스템이다. Mercury가 System.exit를 호출하더라도 이미
 * flush된 줄은 남는다. 받은 인자는 그대로 Mercury에 전달한다.
 */
public final class Runner {

    public static void main(String[] args) throws Exception {
        final FileOutputStream f = new FileOutputStream("/files/web_output.txt");
        final PrintStream tee = new PrintStream(f, true, "UTF-8");
        System.setOut(tee);
        System.setErr(tee);

        try {
            org.modcs.MercuryMain.main(args);
        } catch (Throwable t) {
            t.printStackTrace(tee);
        } finally {
            tee.flush();
            f.getFD().sync();
            f.close();
        }
    }

    private Runner() {}
}
