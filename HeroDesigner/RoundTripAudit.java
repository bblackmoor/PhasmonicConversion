import com.hero.*;
import com.hero.objects.*;
import java.io.*;
import java.nio.file.*;
import java.util.*;
import org.jdom.*;
import org.jdom.output.*;

/** Uses HERO Designer's own supported headless startup and model serializer. */
public class RoundTripAudit {
 static String snapshot(Hero h) throws Exception {
  HeroDesigner.activeHero=h;
  StringBuilder s=new StringBuilder();
  s.append(h.getSpentTotal()).append('|').append(h.getDisadsUsed()).append('|').append(h.getBasePoints()).append('|').append(h.getExperience()).append('\n');
  for(String sec:new String[]{"Characteristics","Skills","Perks","Talents","Maneuvers","Powers","Disads","Equipment"}){
   ArrayList list=(ArrayList)Hero.class.getMethod("get"+sec).invoke(h);
   for(Object o:list){GenericObject g=(GenericObject)o;
    s.append(sec).append('|').append(g.getID()).append('|').append(g.getXMLID()).append('|').append(g.getParentID()).append('|').append(g.isUltra()).append('|').append(g.getLevels()).append('|').append(g.getActiveCost()).append('|').append(g.getRealCost()).append('|').append(g.getColumn2Output().replace("Knowledge Skill:","KS:")).append('|').append(g.getNotes()).append('\n');
   }
  }
  return s.toString();
 }
 public static void main(String[] args)throws Exception {
  HeroDesigner.getInstance(true);
  boolean verifyOnly=args.length>0 && args[0].equals("--verify-only");
  for(String f:args){
   if(f.equals("--verify-only"))continue;
   Hero h=new Hero(new File(f));HeroDesigner.activeHero=h;
   String before=snapshot(h);
   if(h.getSpentTotal()!=250 || h.getDisadsUsed()!=75 || h.getBasePoints()!=175 || h.getDisadPoints()!=75 || h.getExperience()!=0)throw new Exception("Unbalanced: "+f+" "+before.split("\n")[0]);
   if(verifyOnly){System.out.println("PASS "+Path.of(f).getFileName()+" | spent=250 | base=175 | disads=75 | experience=0 | balance=0");continue;}
   Path saved=Path.of(f+".roundtrip");
   Format fmt=Format.getPrettyFormat().setEncoding("UTF-16");
   try(OutputStream os=Files.newOutputStream(saved)){new XMLOutputter(fmt).output(new Document(h.getSaveXML()),os);}
   Hero again=new Hero(saved.toFile());HeroDesigner.activeHero=again;
   String after=snapshot(again);
   if(!before.equals(after)){
    Files.writeString(Path.of(f+".before.txt"),before);Files.writeString(Path.of(f+".after.txt"),after);
    throw new Exception("Save/reopen changed purchases: "+f);
   }
   Files.move(saved,Path.of(f),StandardCopyOption.REPLACE_EXISTING);
   System.out.println("PASS "+Path.of(f).getFileName()+" | spent=250 | base=175 | disads=75 | experience=0 | balance=0 | save/reopen unchanged");
  }
  System.exit(0);
 }
}
